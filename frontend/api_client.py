"""API Client — wraps all FastAPI backend calls."""
import os
import subprocess
import sys
import time
from urllib.parse import urlparse

from dotenv import load_dotenv

import requests
import streamlit as st

load_dotenv()
BASE = os.getenv("BACKEND_URL", "http://127.0.0.1:8001").rstrip("/")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _backend_port():
    return urlparse(BASE).port or 8001


def _backend_command():
    return [
        sys.executable,
        "-m",
        "uvicorn",
        "backend.main:app",
        "--host",
        "127.0.0.1",
        "--port",
        str(_backend_port()),
    ]


def _backend_hint():
    return " ".join(_backend_command())


def _wait_for_backend(timeout=10):
    end = time.time() + timeout
    while time.time() < end:
        try:
            if requests.get(f"{BASE}/api/health", timeout=2).status_code == 200:
                return True
        except requests.exceptions.RequestException:
            time.sleep(0.5)
    return False


def _ensure_backend_running():
    """Start the local backend once if the frontend was launched by itself."""
    if st.session_state.get("_backend_autostart_attempted"):
        return False

    st.session_state["_backend_autostart_attempted"] = True
    try:
        subprocess.Popen(
            _backend_command(),
            cwd=ROOT,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
    except OSError:
        return False

    return _wait_for_backend()


def _connection_error():
    st.error(f"Cannot reach backend. Start it with: {_backend_hint()}")
    st.stop()

def _headers():
    return {"Authorization": f"Bearer {st.session_state.get('token', '')}"}

def _get(path, params=None):
    try:
        r = requests.get(f"{BASE}{path}", headers=_headers(), params=params, timeout=60)
        if r.status_code == 401:
            st.session_state.clear(); st.rerun()
        r.raise_for_status()
        return r.json()
    except requests.exceptions.ConnectionError:
        if _ensure_backend_running():
            return _get(path, params)
        _connection_error()
    except requests.exceptions.HTTPError as e:
        try: detail = e.response.json().get("detail", str(e))
        except: detail = str(e)
        raise RuntimeError(detail)

def _post(path, json=None, data=None):
    try:
        r = requests.post(f"{BASE}{path}", headers=_headers(), json=json, data=data, timeout=30)
        r.raise_for_status()
        try: return r.json()
        except: return {}
    except requests.exceptions.ConnectionError:
        if _ensure_backend_running():
            return _post(path, json, data)
        _connection_error()
    except requests.exceptions.HTTPError as e:
        try: detail = e.response.json().get("detail", str(e))
        except: detail = str(e)
        raise RuntimeError(detail)

def _delete(path):
    try:
        r = requests.delete(f"{BASE}{path}", headers=_headers(), timeout=15)
        r.raise_for_status()
        try: return r.json()
        except: return {}
    except requests.exceptions.ConnectionError:
        if _ensure_backend_running():
            return _delete(path)
        _connection_error()
    except requests.exceptions.HTTPError as e:
        try: detail = e.response.json().get("detail", str(e))
        except: detail = str(e)
        raise RuntimeError(detail)

# ── Auth ──────────────────────────────────────────────────────────────────────
def login(username, password):
    return _post("/api/auth/login", data={"username": username, "password": password})

def register(username, email, password):
    return _post("/api/auth/register", json={"username": username, "email": email, "password": password})

def get_me():
    return _get("/api/auth/me")

def update_profile(email=None, password=None):
    payload = {}
    if email: payload["email"] = email
    if password: payload["password"] = password
    r = requests.put(f"{BASE}/api/auth/profile", headers=_headers(), json=payload, timeout=15)
    r.raise_for_status()
    try: return r.json()
    except: return {}

# ── Weather ───────────────────────────────────────────────────────────────────
def search_weather(city, unit="metric"):
    return _get("/api/weather/search", params={"city": city, "unit": unit})

# ── History ───────────────────────────────────────────────────────────────────
def get_history():
    return _get("/api/history") or []

def delete_history_entry(entry_id):
    return _delete(f"/api/history/{entry_id}")

def clear_history():
    r = requests.delete(f"{BASE}/api/history", headers=_headers(), timeout=15)
    r.raise_for_status()
    try: return r.json()
    except: return {}

# ── Saved Cities ──────────────────────────────────────────────────────────────
def get_saved_cities():
    return _get("/api/cities") or []

def add_city(city, country, condition, temperature, emoji):
    return _post("/api/cities", json={"city": city, "country": country,
        "condition": condition, "temperature": temperature, "emoji": emoji})

def remove_city(city_id):
    return _delete(f"/api/cities/{city_id}")

# ── Health ────────────────────────────────────────────────────────────────────
def health_check():
    try:
        r = requests.get(f"{BASE}/api/health", timeout=3)
        return r.status_code == 200
    except: return False

"""Cross-version Streamlit page navigation helper."""
import os
import streamlit as st


PAGE_LABELS = {
    "Dashboard": "Dashboard",
    "Search History": "Search History",
    "Saved Cities": "Saved Cities",
    "Profile": "Profile",
    "Settings": "Settings",
}

PAGE_PATH_LABELS = {
    "1_Dashboard": "Dashboard",
    "2_Comparison": "Comparison",
    "3_History": "Search History",
    "4_Saved_Cities": "Saved Cities",
    "5_Settings": "Settings",
    "6_Profile": "Profile",
}


def _normalize_page_target(page_target: str) -> str:
    """Map a page label, route, or script path to the app's internal page label."""
    if not page_target:
        return "Dashboard"

    normalized = page_target.strip()
    if normalized in PAGE_LABELS:
        return PAGE_LABELS[normalized]

    if normalized in {"app.py", "frontend/app.py", "/", "./app.py"}:
        return "Dashboard"

    if normalized.startswith("pages/") or normalized.startswith("frontend/pages/"):
        file_name = os.path.basename(normalized).replace(".py", "")
        return PAGE_PATH_LABELS.get(file_name, "Dashboard")

    if normalized.endswith(".py"):
        file_name = os.path.basename(normalized).replace(".py", "")
        return PAGE_PATH_LABELS.get(file_name, "Dashboard")

    return PAGE_LABELS.get(normalized, "Dashboard")


def get_page_route(page_path: str) -> str:
    """Map internal app page paths to the public Streamlit routes used by this app."""
    label = _normalize_page_target(page_path)
    if label == "Dashboard":
        return "/"
    return "/" + label.replace(" ", "_")


def switch_page(page_target: str) -> None:
    """Switch to another page using the app's in-memory router."""
    label = _normalize_page_target(page_target)
    st.session_state["active_page"] = label
    st.rerun()

"""
run.py — Starts the FastAPI backend and Streamlit frontend together.
Usage: python run.py
"""
import socket
import subprocess, sys, os, time, webbrowser, threading

ROOT = os.path.dirname(os.path.abspath(__file__))


def find_free_port(preferred: int = 8001) -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            s.bind(("127.0.0.1", preferred))
            return preferred
        except OSError:
            s.bind(("127.0.0.1", 0))
            return s.getsockname()[1]


def wait_for_backend(port: int, timeout: int = 15):
    import requests
    start = time.time()
    url = f"http://127.0.0.1:{port}/api/health"
    while time.time() - start < timeout:
        try:
            res = requests.get(url, timeout=2)
            if res.status_code == 200:
                return True
        except Exception:
            time.sleep(1)
    return False


def start_backend(port: int):
    print(f"[BACKEND] Starting FastAPI on http://localhost:{port} ...")
    subprocess.run(
        [sys.executable, "-m", "uvicorn", "backend.main:app",
         "--host", "0.0.0.0", "--port", str(port), "--reload"],
        cwd=ROOT,
    )


def start_frontend(backend_port: int, frontend_port: int):
    print("[FRONTEND] Waiting for backend to become available...")
    if not wait_for_backend(backend_port):
        print(f"[FRONTEND] Backend did not become available on http://localhost:{backend_port} in time.")
    else:
        print(f"[FRONTEND] Backend is ready at http://localhost:{backend_port}")

    print(f"[FRONTEND] Starting Streamlit on http://localhost:{frontend_port} ...")
    env = os.environ.copy()
    env["BACKEND_URL"] = f"http://127.0.0.1:{backend_port}"
    subprocess.run(
        [sys.executable, "-m", "streamlit", "run", "frontend/app.py",
         "--server.address", "0.0.0.0",
         "--server.port", str(frontend_port),
         "--server.headless", "true",
         "--theme.base", "dark",
         "--theme.primaryColor", "#6366f1",
         "--theme.backgroundColor", "#06070d",
         "--theme.secondaryBackgroundColor", "#0d0f1f",
         "--theme.textColor", "#e2e8f0",
         ],
        cwd=ROOT,
        env=env,
    )

def open_browser(frontend_port: int):
    time.sleep(5)
    webbrowser.open(f"http://localhost:{frontend_port}")

if __name__ == "__main__":
    print("="*55)
    print("  🌤️  Weather Activity Advisor v2.0")
    print("  Full-Stack: FastAPI + Streamlit + SQLite")
    print("="*55)

    # Check .env exists
    env_path = os.path.join(ROOT, ".env")
    if not os.path.exists(env_path):
        print("\n⚠️  No .env file found. Creating from template...")
        example = os.path.join(ROOT, ".env.example")
        if os.path.exists(example):
            import shutil
            shutil.copy(example, env_path)
            print("   .env created. Edit it to add your OWM_API_KEY.")
        else:
            with open(env_path, "w") as f:
                f.write("OWM_API_KEY=\nSECRET_KEY=supersecretjwtkey2026\nALGORITHM=HS256\nACCESS_TOKEN_EXPIRE_MINUTES=10080\nOLLAMA_URL=http://localhost:11434\nOLLAMA_MODEL=llama3.1\nDATABASE_URL=sqlite:///./weather.db\nBACKEND_URL=http://127.0.0.1:8001\n")

    print("\n📦 Installing dependencies...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt", "-q"], cwd=ROOT)

    print("\n🚀 Launching servers...")
    backend_port = find_free_port(8001)
    frontend_port = find_free_port(8501)
    t_back = threading.Thread(target=start_backend, args=(backend_port,), daemon=True)
    t_front = threading.Thread(target=start_frontend, args=(backend_port, frontend_port), daemon=True)
    t_open  = threading.Thread(target=open_browser, args=(frontend_port,), daemon=True)

    t_back.start()
    t_front.start()
    t_open.start()

    try:
        t_back.join()
        t_front.join()
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down servers...")
        sys.exit(0)

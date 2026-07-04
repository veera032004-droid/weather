#!/usr/bin/env sh
set -eu

cd "$(dirname "$0")"

echo "============================================"
echo "  Weather Activity Advisor v2.0"
echo "============================================"

echo "[1/2] Starting FastAPI backend on port 8001..."
python3 -m uvicorn backend.main:app --host 127.0.0.1 --port 8001 &
BACKEND_PID=$!

cleanup() {
  kill "$BACKEND_PID" 2>/dev/null || true
}
trap cleanup EXIT INT TERM

sleep 4

echo "[2/2] Starting Streamlit frontend on port 8501..."
BACKEND_URL=http://127.0.0.1:8001 python3 -m streamlit run frontend/app.py --server.port 8501

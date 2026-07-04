@echo off
cd /d "%~dp0"
echo ============================================
echo   Weather Activity Advisor v2.0
echo ============================================

echo [1/2] Starting FastAPI backend on port 8001...
start "Backend" cmd /k "cd /d %~dp0 && py -m uvicorn backend.main:app --host 127.0.0.1 --port 8001"
timeout /t 4 /nobreak >nul

echo [2/2] Starting Streamlit frontend on port 8501...
start "Frontend" cmd /k "cd /d %~dp0 && py -m streamlit run frontend/app.py --server.port 8501"
timeout /t 5 /nobreak >nul

start http://localhost:8501
echo Done! App running at http://localhost:8501
pause

@echo off
cd /d "%~dp0"
start "" http://localhost:8000
where py >nul 2>nul && (py -m http.server 8000 & exit /b)
where python >nul 2>nul && (python -m http.server 8000 & exit /b)
where npx >nul 2>nul && (npx --yes http-server -p 8000 -c-1 & exit /b)
echo Please install Python from https://www.python.org/downloads/ and run this file again.
pause

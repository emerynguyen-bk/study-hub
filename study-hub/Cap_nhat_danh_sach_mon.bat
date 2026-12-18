@echo off
chcp 65001 >nul
cd /d "%~dp0"
py auto_sync_subjects.py
echo.
echo Xong! Gio ban chi can keo thu muc study-hub vao nut Drop tren Netlify.
pause

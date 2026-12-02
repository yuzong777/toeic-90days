@echo off
chcp 65001 >nul
title 新制多益 90 天全方位備考系統
cd /d "%~dp0"
python server.py --port 8765 --open
pause

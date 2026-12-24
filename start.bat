@echo off
cd /d "%~dp0"
where node >nul 2>nul || (echo Instaleaza Node.js 22 sau mai nou de pe https://nodejs.org & pause & exit /b 1)
if not exist node_modules call npm install || (pause & exit /b 1)
call npm start
pause

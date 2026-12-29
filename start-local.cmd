@echo off
title Semora (local)
cd /d "%~dp0"
rem With server\.env and Node.js Semora runs with MongoDB, otherwise as before
if not exist server\.env goto plain
where node >nul 2>nul || goto plain
if not exist server\node_modules\mongodb (
  echo First start: getting the MongoDB driver...
  pushd server
  call npm ci --omit=dev --no-audit --no-fund
  popd
)
if not exist server\node_modules\mongodb goto plain
node server\local.mjs
pause
exit /b
:plain
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0start-local.ps1"
pause

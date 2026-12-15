@echo off
REM Commit all changes in this folder and push to GitHub (first run also sets up git).
cd /d "%~dp0"
if not exist .git git init -b main
git add -A
git commit -m "Update study portal: sidebar groups, overview completion table, notes and checklist"
git remote get-url origin >nul 2>&1 || git remote add origin https://github.com/meiyaz/masters-cse.git
git push -u origin main
echo.
echo Done. Site: https://meiyaz.github.io/masters-cse/  (updates in about a minute)
pause

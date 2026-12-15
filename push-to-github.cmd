@echo off
REM One-time setup: create the git repo, commit everything and push to GitHub.
cd /d "%~dp0"
if not exist .git git init -b main
git add -A
git commit -m "M.E. CSE Sem I study portal: syllabus notes, checklist, CAT/assignment answers, PDFs; GitHub Pages site in docs/"
git remote get-url origin >nul 2>&1 || git remote add origin https://github.com/meiyaz/masters-cse.git
git push -u origin main
echo.
echo Now enable GitHub Pages: repo Settings - Pages - Deploy from a branch - main - /docs - Save
pause

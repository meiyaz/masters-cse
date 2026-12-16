@echo off
cd /d "%~dp0"
rem Remove files no longer used (Supabase, old report, old generators)
if exist docs\vendor rmdir /s /q docs\vendor
if exist docs\config.js del /q docs\config.js
if exist supabase rmdir /s /q supabase
if exist docs\pdf\Checking_Report.pdf del /q docs\pdf\Checking_Report.pdf
for %%n in (3 4 5 6 7 8) do if exist source\make_index%%n.py del /q source\make_index%%n.py
if exist make_index3.py for %%n in (3 4 5 6 7 8) do if exist make_index%%n.py del /q make_index%%n.py
if not exist .git git init -b main
git add -A
git commit -m "Full official syllabus per course; Turso cloud sync replaces Supabase; remove corrections page"
git remote get-url origin || git remote add origin https://github.com/meiyaz/masters-cse.git
git push -u origin main
pause

@echo off
cd /d "%~dp0"
rem Remove files no longer used (Supabase, old report, old generators)
if exist docs\vendor\supabase-2.119.2.js del /q docs\vendor\supabase-2.119.2.js
if exist docs\config.js del /q docs\config.js
if exist supabase rmdir /s /q supabase
if exist docs\pdf\Checking_Report.pdf del /q docs\pdf\Checking_Report.pdf
for %%n in (3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21) do if exist source\make_index%%n.py del /q source\make_index%%n.py
if exist make_index3.py for %%n in (3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21) do if exist make_index%%n.py del /q make_index%%n.py
rem Old combined syllabus-and-notes PDFs, replaced by separate Syllabus and Notes PDFs
for %%f in (CNM DSA IoT PCA OOSE OR ADS_Lab NP_Lab) do if exist docs\pdf\%%f_Syllabus_Notes.pdf del /q docs\pdf\%%f_Syllabus_Notes.pdf
if not exist .git git init -b main
git add -A
git commit -m "Separate Syllabus and Notes tabs; detailed notes for every topic; lab manuals with tested programs; separate syllabus, notes and lab manual PDFs"
git remote get-url origin || git remote add origin https://github.com/meiyaz/masters-cse.git
git push -u origin main
pause

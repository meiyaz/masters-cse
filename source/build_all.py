"""Rebuild the whole site: answers HTML, per-paper PDFs, syllabus, notes and lab manual PDFs, combined PDF and docs/index.html.
Needs: Python 3, pandoc, Google Chrome (or Chromium) and poppler-utils (pdfunite) on PATH.
Usage:  python build_all.py   (set CHROME=path\\to\\chrome.exe on Windows if needed)"""
import os, json, subprocess, sys
W = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get('CHROME', 'google-chrome')
def run(script): subprocess.run([sys.executable, os.path.join(W, script)], check=True)
run('site_build.py')
for src, dst in json.load(open(os.path.join(W, 'pdfjobs.json'))):
    subprocess.run([CHROME, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--print-to-pdf=' + dst, src], capture_output=True)
run('build3.py')
run('make_index22.py')
print('Done: open docs/index.html')

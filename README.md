# masters-cse — M.E. CSE study portal

Study site for M.E. Computer Science & Engineering, Semester I (2026–27).

- **Syllabus & class notes:** unit-wise revision notes for every subject, with links to the questions that practise each topic.
- **Checklist:** tick topics revised and questions answered. Ticks are saved in your browser (localStorage).
- **Papers:** CAT-I, CAT-II and Assignment I–III with checked, full answers. Each answer's length matches its marks.
- **PDFs:** one per paper, a syllabus-and-notes PDF per subject, and one combined PDF.
- **Courses:** CNM, DSA, IoT, PCA, OOSE, OR, plus the ADS Lab and NP Lab experiment lists.

Live site (after GitHub Pages is enabled): https://meiyaz.github.io/masters-cse/

## Folder layout

| Path | What it holds |
|---|---|
| `docs/` | The published site: `index.html` and `pdf/`. GitHub Pages serves this folder. |
| `source/md/` | Answers in Markdown: one file per subject and paper type. |
| `source/notes/` | Syllabus class notes (`@unit` / `@topic` blocks, with `\| c1:Q8 (A); a1:...` practice links). |
| `source/question_papers/` | Original question papers and the syllabus PDF. |
| `source/*.py` | Build scripts. |

## Rebuild

You need Python 3, pandoc, Google Chrome or Chromium, and poppler (`pdfunite`).

```
python source/build_all.py
```

On Windows, if Chrome is not on PATH, first run `set CHROME="C:\Program Files\Google\Chrome\Application\chrome.exe"`.

## Adding another semester

The page reads a `sems` list (built in `source/build3.py`); Semester II–IV show as "not added yet". To add a semester:

1. Add that semester's notes and papers under `source/`.
2. Add its subjects to `SUBJ` in `build3.py` as a second semester entry.
3. Rebuild.

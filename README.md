# CS 341 Final Prep

Open `index.html` in a browser. Math rendering loads MathJax from a CDN, so you need internet.
Progress and flags are saved in that browser only (they do not sync with the claude.ai page).

## Editing
Edit the source files, then run `python3 build.py` inside this folder.

| File | Contents |
|---|---|
| page.html | layout, styles and app logic |
| notes.txt | note cards |
| full.txt | full typed lecture notes |
| problems.txt | workbook long-answer questions |
| sketches.txt | DP answer sketches |
| quiz.txt | multiple choice and true/false (add new ones at the end to keep saved progress aligned) |
| pages/ | original lecture page images |

`build.py` writes `index.html` (standalone) and `cs341-final-prep.html` (the claude.ai version).

# Sem VII - Question Banks & Answers

**[Live site: https://karthikeyapodicheti.github.io/exam-question-bank/](https://karthikeyapodicheti.github.io/exam-question-bank/)**

Question banks, previous papers and crash notes for the B.E. Sem VII backlog exams.
Methodist College of Engineering & Technology (MCET), Abids, Hyderabad - AI & DS - M21 scheme - Osmania University.

Every question is in exam order, marked as SAQ or LAQ, with the paper code on the page.

## Pages

| Paper | Code | What it is |
|---|---|---|
| [Deep Learning - Unit I Part A](https://karthikeyapodicheti.github.io/exam-question-bank/dl/dl-unit1-partA.html) | 1PC713AD | Neurons, perceptron vs MLP, activation functions - 15 two-mark answers with diagrams |
| [Deep Learning - Unit II Part A](https://karthikeyapodicheti.github.io/exam-question-bank/dl/dl-unit2-partA.html) | 1PC713AD | Backprop, optimizers, bias-variance, regularization - 17 two-mark answers with diagrams |
| [Deep Learning - Unit III Part A](https://karthikeyapodicheti.github.io/exam-question-bank/dl/dl-unit3-partA.html) | 1PC713AD | CNNs, LeNet to ResNet, object detection - 17 two-mark answers with diagrams |
| [Deep Learning - Gap fillers Part A](https://karthikeyapodicheti.github.io/exam-question-bank/dl/dl-gaps-partA.html) | 1PC713AD | Unit II + Unit III gap-filler questions - 8 two-mark answers with diagrams |
| [Deep Learning - Part B high-yield](https://karthikeyapodicheti.github.io/exam-question-bank/dl/dl-partB-highyield.html) | 1PC713AD | 16 likely LAQs across units I-V - 8-mark plan, diagram and write-this bullets on each |
| [Data Science - Question Bank](https://karthikeyapodicheti.github.io/exam-question-bank/data-science-qb.html) | 1PC509AD | Units 1-5, SAQ + LAQ |
| [Data Science - Crash Notes](https://karthikeyapodicheti.github.io/exam-question-bank/ds-crash-all-units.html) | 1PC509AD | All units, condensed |
| [Data Science - Unit I Q&A](https://karthikeyapodicheti.github.io/exam-question-bank/ds-unit1-qa.html) | 1PC509AD | 20 questions with model answers, Part A + Part B, diagram on every Part B answer |
| [Data Science - Unit II Q&A](https://karthikeyapodicheti.github.io/exam-question-bank/ds-unit2-qa.html) | 1PC509AD | Descriptive statistics, EDA, inference - 20 questions, diagram on every Part B answer |
| [Data Science - Unit III LAQ](https://karthikeyapodicheti.github.io/exam-question-bank/ds-unit3-laq.html) | 1PC509AD | R programming - six Tier 1 long answers, diagram + draw-it box on each |
| [Data Science - Part A, all 50](https://karthikeyapodicheti.github.io/exam-question-bank/ds-part-a-all-units.html) | 1PC509AD | All 50 two-mark answers, unit by unit |
| [Maths-II - Jan 2025 Paper](https://karthikeyapodicheti.github.io/exam-question-bank/m2-previous-paper-jan2025.html) | BS202HS | Actual previous paper, Part A + Part B |
| [Maths-II - QB mapped to M21](https://karthikeyapodicheti.github.io/exam-question-bank/qb-m2-mapped.html) | BS202HS | M24 question bank remapped to your syllabus units |
| [Maths-II - Friend's QB](https://karthikeyapodicheti.github.io/exam-question-bank/qb-m2-friend.html) | BS202HS | Peer question bank, unit by unit |
| [Maths-II - Crash Notes](https://karthikeyapodicheti.github.io/exam-question-bank/m2-crash-all-units.html) | BS202HS | All units, condensed |
| [Laplace Transforms - Unit V](https://karthikeyapodicheti.github.io/exam-question-bank/m2-unit5-laplace.html) | BS202HS | Notes + worked problems |
| [Laplace - Cheat Sheet](https://karthikeyapodicheti.github.io/exam-question-bank/m2-unit5-laplace-cheatsheet.html) | BS202HS | Formula sheet and drills |

Home page: <https://karthikeyapodicheti.github.io/exam-question-bank/>

## Repo layout

```
sources/    the markdown question banks and notes (edit these)
build.py    markdown -> static site, no dependencies
docs/       generated site, served by GitHub Pages
```

`docs/source/` holds a copy of each markdown file so every page has a
**Raw markdown** link.

## Rebuild

```bash
python build.py
```

Then commit and push `docs/`. GitHub Pages serves `docs/` from `main`
(Settings > Pages > Deploy from a branch > main / docs).

## Notes

- Content is for revision, not a substitute for the official M21 syllabus.
- No answers are graded; check anything numeric against your textbook.

Built with [Cloudroom](https://cloudroom.dev)

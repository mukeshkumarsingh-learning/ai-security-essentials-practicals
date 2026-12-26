# AI Security From First Principles: practical companion
Author: Mukesh Kumar Singh. Free companion to the YouTube series.

All data are synthetic and invented by a script. They are not observations of any real system, business or person. These exercises teach reasoning with numbers; they are not tests, benchmarks, assessments or advice. Do not use the outputs to configure or approve a real system.

The eight activities are short, numbers-based, and use only a spreadsheet or paper. Each folder has README.md (task), data.csv (invented data), worksheet.csv (blank) and SOLUTION.md (computed reference answer). Everything is produced by `python3 tools/generate.py` and checked by `python3 tools/verify.py`; no content is hand-edited.

| Activity | Topic | Related episodes | Minutes |
|---|---|---|---:|
| [P01](exercises/P01/README.md) | Same kind of number, different risk | 6, 27 | 20 |
| [P02](exercises/P02/README.md) | Does the confidence score mean what it says? | 27, 35 | 20 |
| [P03](exercises/P03/README.md) | Audit a messy dataset | 8, 9 | 20 |
| [P04](exercises/P04/README.md) | Has the world changed? | 12 | 20 |
| [P05](exercises/P05/README.md) | Expected loss and risk appetite | 22, 23, 25 | 25 |
| [P06](exercises/P06/README.md) | How much evidence is enough? | 35 | 20 |
| [P07](exercises/P07/README.md) | Single points of failure | 17, 18 | 25 |
| [P08](exercises/P08/README.md) | Compare error rates across groups | 29, 30 | 20 |

## Which lab video uses which folder

| Lab video | Folder |
|---|---|
| Module 2, Lab 1: Audit a messy dataset | exercises/P03 |
| Module 2, Lab 2: Has the world changed? | exercises/P04 |
| Module 3, Lab 1: One failure, many effects | exercises/P07 |
| Module 5, Lab 1: Putting numbers on risk | exercises/P05 |
| Module 6, Lab 1: Same accuracy, different risk | exercises/P01 |
| Module 6, Lab 2: Comparing error rates across groups | exercises/P08 |
| Module 7, Lab 1: Does the score mean what it says? | exercises/P02 |
| Module 7, Lab 2: Same rate, different certainty | exercises/P06 |

A one-click download of all exercises is attached to the v1.0 release.

## How to use

New here? Start with the welcome video on the course channel. Repository: [https://github.com/mukeshkumarsingh-learning/ai-security-practicals](https://github.com/mukeshkumarsingh-learning/ai-security-essentials-practicals)

1. Watch the matching practical video on the course channel, pausing when it tells you to.
2. Open the exercise folder. Read README.md, then work from data.csv and record your answers in worksheet.csv (or on paper).
3. Only then open SOLUTION.md and compare. Your wording may differ; the numbers should match.

No accounts, code or special software are needed. A spreadsheet is enough. If you are comfortable with Python, `python3 tools/verify.py` regenerates every file and confirms the data and solutions are exactly reproducible.

## Licence

MIT. You may copy, adapt and teach from these files, keeping the copyright notice (see LICENSE).

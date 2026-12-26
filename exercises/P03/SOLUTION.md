# P03 solution
Reference answer, computed by the generator. Try the exercise first. Your reasoning may differ in wording; the numbers should match.

| Defect | Count | Example ids |
|---|---:|---|
| Missing category | 8 | M006, M029, M038 |
| Duplicate message text (extra exact copies, same category) | 6 | M121, M122, M123 |
| Priority outside 1-5 | 5 | M003, M044, M077 |
| Same text, different category (conflicting pairs, each pair counted once) | 4 | conflict case 1, conflict case 2, conflict case 3 |

In total 10 rows repeat the text of another row: 6 exact extra copies plus one extra row in each of the 4 conflicting pairs. The file cannot reveal labels that are wrong but plausible. Duplicates can inflate test results; conflicting labels teach contradictory lessons; missing values need a decision, not a silent fix.

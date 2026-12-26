# P05 solution
Reference answer, computed by the generator. Try the exercise first. Your reasoning may differ in wording; the numbers should match.

| Rank | Scenario | Expected loss | After safeguard |
|---:|---|---:|---:|
| 1 | Unnoticed model update changes behaviour | 1,000 | 600 |
| 2 | Supplier outage for two days | 750 | 525 |
| 3 | Misrouted urgent complaint | 600 | 300 |
| 4 (tie) | Customer details shown to wrong staff | 400 | 160 |
| 4 (tie) | Staff trust the tool too much | 400 | 320 |
| 6 | Poisoned reference documents | 300 | 150 |

Total before: 3,450. Total after: 2,055. Appetite limit 2,500: before fails, after passes.

An average hides a rare, large loss: 'Customer details shown to wrong staff' ranks 4 of 6 (tied) on expected loss (400) but costs 20,000 if it happens. Appetite should be judged on both the average and the worst plausible year, and the inputs here are guesses, not measurements.

# P04 - Has the world changed?
**About 20 minutes | Related episodes: 12 | No code, accounts or hardware needed.**

All data are synthetic and invented by a script. They are not observations of any real system, business or person. These exercises teach reasoning with numbers; they are not tests, benchmarks, assessments or advice. Do not use the outputs to configure or approve a real system.

data.csv gives invented weekly counts of support messages by category for 8 weeks. The model was trained when the mix was 40% delivery, 30% billing, 20% product, 10% account.

1. For each week compute the total and each category's share of that week's total (the share columns in worksheet.csv).
2. Distance from the training mix = half the sum of the absolute differences between the week's shares and the training shares (0 = identical, 1 = completely different).
3. In which week does the distance first exceed 0.10?
4. A distance does not say whether the model got worse. Name two further checks you would run before changing anything.

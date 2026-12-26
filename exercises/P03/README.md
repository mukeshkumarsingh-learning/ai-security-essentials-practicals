# P03 - Audit a messy dataset
**About 20 minutes | Related episodes: 8, 9 | No code, accounts or hardware needed.**

All data are synthetic and invented by a script. They are not observations of any real system, business or person. These exercises teach reasoning with numbers; they are not tests, benchmarks, assessments or advice. Do not use the outputs to configure or approve a real system.

data.csv has 134 invented labelled messages with deliberate defects.

1. Count each defect type in worksheet.csv and list a few example ids. A spreadsheet filter or sort is enough. Count duplicate_message_text as extra exact copies (same text, same category) of an earlier message. Rows whose text is 'conflict case N' belong only to same_text_different_category: count each conflicting pair once.
2. For each defect, say how it could make a trained model behave badly.
3. Which defect would you fix first, and which would you only record? Say why.
4. Which defects could you NOT find from this file alone (for example, wrong labels that look valid)?

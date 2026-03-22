# Google Docs / Word Submission Guide

## Best File To Copy From

Use:

- [submission_ready_report.md](/Users/diegocordova/Desktop/COGS181/COGS181_Final_Project/report/submission_ready_report.md)

That file is already organized in the right paper order.

## Recommended Formatting

If you are using Google Docs or Word, use this format unless your instructor gives a stricter template:

- Font: `Times New Roman`
- Body size: `11 pt`
- Title size: `14 pt` bold
- Section heading size: `12 pt` bold
- Line spacing: `1.15` or `single`
- Margins: `1 inch` on all sides
- Alignment: left aligned
- Paragraph spacing:
  - `0 pt` before
  - `6 pt` after

## Copy-Paste Order

Paste the report in this order:

1. Title
2. Author / course lines
3. Abstract
4. Introduction
5. Method
6. Experiments
7. Conclusion
8. References

## What To Replace Before Submission

- Replace `[Your Name]` with your real name.
- If needed, add your PID or student ID under the author line.
- Remove any notes like “Figure placement suggestion” after you insert the actual figures.

## How To Insert The Results Table

Option 1, easiest:

- Copy the markdown table from `submission_ready_report.md`
- Paste it into Google Docs or Word
- If the paste does not become a table automatically, use `Insert -> Table` with `8` columns and `5` rows

Column names:

- Run Name
- Dataset
- Model
- Hidden Size
- Seq Len
- Iterations
- Test Loss
- Test BPC

## How To Insert Figures

Use the saved loss plots from:

- [plots](/Users/diegocordova/Desktop/COGS181/COGS181_Final_Project/plots)

Recommended figures:

- `shakespeare_rnn_h128_loss.png`
- `shakespeare_lstm_h128_loss.png`
- `dickens_rnn_h128_loss.png`
- `dickens_lstm_h128_loss.png`

If you want a cleaner report, include only two figures:

- Shakespeare: RNN vs LSTM
- Dickens: RNN vs LSTM

Suggested captions:

- `Figure 1. Training and validation loss for the Shakespeare RNN model.`
- `Figure 2. Training and validation loss for the Shakespeare LSTM model.`
- `Figure 3. Training and validation loss for the Dickens RNN model.`
- `Figure 4. Training and validation loss for the Dickens LSTM model.`

## Clean Submission Checklist

- Title is centered and bold
- Your name is filled in
- All section headings are bold
- Table 1 is labeled
- Figures have captions
- References are present
- Report is exported as PDF before submission
- Code folder or GitHub link is attached separately

## Suggested Final Document Order

Use this exact order in Docs/Word:

1. Title
2. Name and course info
3. Abstract
4. `1. Introduction`
5. `2. Method`
6. `3. Experiments`
7. Table 1
8. Figures
9. `4. Conclusion`
10. References

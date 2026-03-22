# Recommended Paper Visualizations

Use these two figures in the paper:

## Figure 1

File:

- `plots/report_figure_1_performance.png`

Caption:

`Figure 1. Final test performance across the four core experiments. For both Shakespeare and Dickens, the LSTM achieved lower test loss and lower bits-per-character than the vanilla RNN, with the Dickens LSTM performing best overall.`

Best placement:

- Section `5.1 Quantitative Results`
- Place immediately after Table 1

## Figure 2

File:

- `plots/report_figure_2_learning_curves.png`

Caption:

`Figure 2. Training and validation loss curves for the Shakespeare and Dickens experiments. In both datasets, the LSTM converged to lower validation loss than the vanilla RNN, supporting the final test-set results.`

Best placement:

- Section `5.1 Quantitative Results`
- Place after the paragraph discussing validation loss

## Why These Two Figures Work

- Figure 1 summarizes the final outcome at a glance.
- Figure 2 shows the training dynamics behind the final result.
- Together they give both endpoint comparison and learning-process evidence.

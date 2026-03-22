# Presentation Outline

## Slide 1

Title:

- Character-Level Text Generation on Shakespeare and Dickens Using RNN and LSTM Models

Subtitle:

- Your name
- COGS 181 Final Project
- Implemented in PyTorch

## Slide 2

Title:

- Motivation

Bullets:

- Character-level modeling exposes strengths and weaknesses clearly
- Must learn spelling, punctuation, formatting, and sequence structure
- Shakespeare and Dickens provide contrasting literary styles

## Slide 3

Title:

- Research Questions

Bullets:

- Does LSTM outperform vanilla RNN?
- Does corpus style affect difficulty?
- Controlled comparison across architecture and dataset

## Slide 4

Title:

- Method

Bullets:

- Character-level vocabulary built from each dataset
- One-hot input, next-character prediction
- Sequence length 128, hidden size 128
- Adam, learning rate 0.005
- 80/10/10 split
- Metrics: test loss, BPC, generated samples

## Slide 5

Title:

- Experimental Setup

Bullets:

- Shakespeare + RNN
- Shakespeare + LSTM
- Dickens + RNN
- Dickens + LSTM
- Same hyperparameters across all runs

## Slide 6

Title:

- Quantitative Results

Content:

- Include a compact table of the 4 runs
- Include Figure 1: `report_figure_1_performance.png`

Main talking points:

- LSTM beats RNN on both datasets
- Dickens LSTM is best overall
- Dickens is easier than Shakespeare

## Slide 7

Title:

- Learning Dynamics

Content:

- Include Figure 2: `report_figure_2_learning_curves.png`

Main talking points:

- LSTM reaches lower validation loss
- Better training trajectory, not just a better final test number

## Slide 8

Title:

- Qualitative Findings and Conclusion

Bullets:

- Low temperature: safer but repetitive
- High temperature: more diverse but noisier
- LSTM samples more coherent than RNN samples
- Main conclusion: LSTM is better for this task
- Future work: larger hidden sizes, GRU, more corpora

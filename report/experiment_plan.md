# Four-Run Experiment Plan

## Goal

Run a clean, controlled comparison across:

- dataset: Shakespeare vs Dickens
- architecture: RNN vs LSTM

Keep the training setup fixed so the comparison is easy to explain in the report.

## Fixed Settings For All Four Runs

- `seq_len = 128`
- `hidden_size = 128`
- `learning_rate = 0.005`
- `num_iters = 3000`
- `print_every = 100`
- `eval_every = 500`
- `val_batches = 20`
- `test_batches = 40`
- `sample_length = 400`
- train/val/test split: `80 / 10 / 10`
- temperatures for saved samples: `0.5`, `1.0`, `1.2`
- random seed: `42`

## The Four Runs

### Run 1

- `dataset_name = 'shakespeare'`
- `model_type = 'rnn'`
- `hidden_size = 128`
- output prefix: `shakespeare_rnn_h128`

### Run 2

- `dataset_name = 'shakespeare'`
- `model_type = 'lstm'`
- `hidden_size = 128`
- output prefix: `shakespeare_lstm_h128`

### Run 3

- `dataset_name = 'dickens'`
- `model_type = 'rnn'`
- `hidden_size = 128`
- output prefix: `dickens_rnn_h128`

### Run 4

- `dataset_name = 'dickens'`
- `model_type = 'lstm'`
- `hidden_size = 128`
- output prefix: `dickens_lstm_h128`

## Run Order

Recommended order:

1. Shakespeare + RNN
2. Shakespeare + LSTM
3. Dickens + RNN
4. Dickens + LSTM

This gives you a same-dataset architecture comparison first, then repeats it on the second corpus.

## What To Save For The Report

For each run, keep:

- summary JSON in `results/`
- history JSON in `results/`
- generated samples TXT in `results/`
- loss plot PNG in `plots/`

## Main Table For The Report

Use these metrics in the main results table:

- dataset
- model
- hidden size
- sequence length
- test loss
- test bits-per-character

## Qualitative Analysis Section

For each dataset, compare the saved generations at:

- temperature `0.5`: safer, more repetitive
- temperature `1.0`: balanced
- temperature `1.2`: more creative, noisier

## Optional Fifth And Sixth Runs If Time Allows

Only do these after the core four runs are finished:

- `shakespeare_lstm_h256`
- `dickens_lstm_h256`

These are useful for a secondary claim that larger hidden size may improve generation quality or lower loss.

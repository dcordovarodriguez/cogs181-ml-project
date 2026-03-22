# Filled Results Table

Using the saved summary JSON files in `results/`, the core four-run results are:

| Run Name | Dataset | Model | Hidden Size | Seq Len | Iterations | Test Loss | Test BPC |
|---|---|---:|---:|---:|---:|---:|---:|
| `shakespeare_rnn_h128` | Shakespeare | RNN | 128 | 128 | 3000 | 2.1804 | 3.1456 |
| `shakespeare_lstm_h128` | Shakespeare | LSTM | 128 | 128 | 3000 | 1.9429 | 2.8030 |
| `dickens_rnn_h128` | Dickens | RNN | 128 | 128 | 3000 | 2.0080 | 2.8970 |
| `dickens_lstm_h128` | Dickens | LSTM | 128 | 128 | 3000 | 1.7034 | 2.4575 |

## Main Takeaways

- `LSTM` outperformed `RNN` on both datasets.
- The best overall model was `dickens_lstm_h128`.
- Dickens was easier to model than Shakespeare under both architectures.

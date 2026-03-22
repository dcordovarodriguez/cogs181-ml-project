# Results Table Template

| Run Name | Dataset | Model | Hidden Size | Seq Len | Iterations | Test Loss | Test BPC |
|---|---|---:|---:|---:|---:|---:|---:|
| `shakespeare_rnn_h128` | Shakespeare | RNN | 128 | 128 | 3000 |  |  |
| `shakespeare_lstm_h128` | Shakespeare | LSTM | 128 | 128 | 3000 |  |  |
| `dickens_rnn_h128` | Dickens | RNN | 128 | 128 | 3000 |  |  |
| `dickens_lstm_h128` | Dickens | LSTM | 128 | 128 | 3000 |  |  |

## Suggested Text Under The Table

- Compare `RNN` vs `LSTM` on Shakespeare.
- Compare `RNN` vs `LSTM` on Dickens.
- Compare whether one corpus is easier to model than the other based on loss and bits-per-character.
- Use saved temperature samples to discuss coherence, repetition, punctuation, and style.

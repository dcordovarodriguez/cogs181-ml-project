# Results Section Draft

## Experimental Results

Table 1 summarizes the performance of the four core experiments. Across both literary corpora, the LSTM architecture consistently outperformed the vanilla RNN. On the Shakespeare dataset, the vanilla RNN achieved a test loss of `2.1804` and a test bits-per-character (BPC) of `3.1456`, whereas the LSTM reduced these values to `1.9429` and `2.8030`, respectively. This corresponds to an approximately `10.9%` reduction in test loss. A similar pattern appeared on the Dickens dataset. The Dickens RNN achieved a test loss of `2.0080` and a test BPC of `2.8970`, while the Dickens LSTM improved to `1.7034` test loss and `2.4575` BPC, a `15.2%` reduction in test loss relative to the RNN baseline.

The best-performing model overall was the Dickens LSTM. This suggests that, under the same hidden size, sequence length, and training budget, the LSTM was better able to capture longer-range dependencies and character-level structure than the vanilla RNN. This result is consistent with the expected advantage of LSTMs in sequential modeling, since the gating mechanism helps preserve information over longer spans of text and reduces the tendency to forget previous context too quickly.

The dataset comparison also revealed a consistent difference in modeling difficulty. Dickens produced lower test loss than Shakespeare for both architectures. For the RNN, the Dickens model achieved a test loss about `7.9%` lower than the Shakespeare model. For the LSTM, the Dickens model achieved a test loss about `12.3%` lower than the Shakespeare counterpart. One likely explanation is that the Dickens corpus in this setup is stylistically more regular at the character level, while Shakespeare includes more abrupt speaker changes, archaic spellings, and dramatic formatting, all of which may increase prediction difficulty.

Qualitative samples reinforced the quantitative findings. At lower temperature settings such as `0.5`, both datasets produced more stable and readable outputs, but the RNN samples tended to become repetitive and fall into short looping fragments. For example, the Shakespeare RNN frequently repeated connective phrases and common character transitions, while the Dickens RNN produced word-like fragments but often lost sentence-level coherence. In contrast, the LSTM samples showed stronger local structure, more word-like spelling, and more convincing sentence flow. The Dickens LSTM in particular generated passages with recognizable narrative rhythm and punctuation patterns, even when many words remained imperfect. The Shakespeare LSTM also preserved dialogue-style formatting better than the Shakespeare RNN, including speaker-like line breaks and more plausible dramatic phrasing.

As temperature increased, the generated text became more diverse but less stable. Temperature `1.0` typically provided a good balance between coherence and novelty, while higher temperatures produced noisier outputs with more broken words and abrupt transitions. This trend supports the common interpretation that temperature is a tradeoff parameter between conservative, repetitive generation and creative but error-prone sampling. Overall, the combined quantitative and qualitative evidence supports the conclusion that LSTM is the stronger architecture for this project and that Dickens was the easier of the two corpora to model under the chosen experimental setting.

## Short Version For A Presentation

- LSTM beat vanilla RNN on both Shakespeare and Dickens.
- Dickens LSTM was the best overall model.
- Dickens was easier than Shakespeare for both architectures.
- Lower temperature produced safer text, while higher temperature increased variety but also noise.

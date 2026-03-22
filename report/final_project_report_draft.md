# Character-Level Text Generation on Shakespeare and Dickens Using RNN and LSTM Models

## Abstract

This project studies character-level language modeling on two literary corpora, Shakespeare and Charles Dickens, using recurrent neural networks implemented in PyTorch. The main goal was to compare a vanilla recurrent neural network (RNN) with a long short-term memory network (LSTM) under a controlled experimental setting. Both models were trained on the same sequence length, hidden size, optimizer, and training budget so that the architecture itself would be the main variable of interest. Performance was evaluated using held-out test loss, bits-per-character (BPC), and qualitative text generation at multiple sampling temperatures. The results show that the LSTM consistently outperformed the vanilla RNN on both datasets. The best overall model was the Dickens LSTM, which achieved the lowest test loss and the most coherent generated samples. These findings support the idea that LSTMs are better suited for capturing longer-range sequential structure in literary text and that corpus style also affects character-level modeling difficulty.

## Introduction

Language modeling is the task of predicting the next token in a sequence given the previous context. Although modern large language models often operate at the word, subword, or token level, character-level modeling remains a useful and instructive setting for studying sequence learning. In a character-level model, the network must learn not only syntax and local word structure, but also punctuation, capitalization, whitespace patterns, dialogue formatting, and longer-range dependencies directly from raw text. This makes character-level text generation a compact but meaningful benchmark for evaluating recurrent neural architectures.

One reason character-level modeling is especially appealing in a course setting is that it exposes the strengths and weaknesses of a model very clearly. If the model is weak, it produces broken words, repetitive fragments, or unstable punctuation. If the model is stronger, it begins to generate word-like sequences, recognizable sentence structure, and style-specific formatting. For literary corpora such as Shakespeare and Dickens, these differences are easy to observe qualitatively because the writing has a distinctive rhythm, vocabulary, and structure. Shakespeare contains many speaker labels, short lines, and dramatic formatting, while Dickens tends to be more narrative and sentence-driven. This contrast makes the two datasets a natural pair for a controlled comparison.

The main architectural focus of this project is the difference between a vanilla RNN and an LSTM. A standard RNN updates its hidden state recurrently and can, in principle, model sequential dependencies over time. However, vanilla RNNs are well known to struggle with longer-term dependencies because information can fade or become unstable as sequences grow longer. LSTMs were introduced to address this issue through gating mechanisms that regulate what information is stored, updated, and forgotten. Because of these gates, LSTMs often produce better performance on sequence tasks where memory over longer spans matters.

This project asks two main questions. First, does an LSTM outperform a vanilla RNN for character-level literary text generation when both are trained under the same experimental conditions? Second, does the dataset itself influence how easily the model learns character-level structure? To answer these questions, four main experiments were conducted: RNN and LSTM on Shakespeare, and RNN and LSTM on Dickens. The models were evaluated using test loss, bits-per-character, loss curves, and generated samples at different temperatures. The resulting analysis shows that model architecture and dataset choice both meaningfully affect performance.

## Method

The project was implemented in PyTorch and built from the recurrent modeling ideas used in the course homework on character-level sequence prediction. Two literary datasets were used. The first corpus was Shakespeare, stored locally as a plain-text file. The second corpus was a plain-text version of Charles Dickens's *Great Expectations*, prepared from a Project Gutenberg source and cleaned to remove the Gutenberg header and footer. Using these two corpora allowed the project to compare not only model architectures, but also stylistic differences between dramatic and narrative text.

For each dataset, the text was processed at the character level. The vocabulary was constructed directly from the unique characters present in the corpus rather than from a fixed global character set. Each character was mapped to an integer index, and each input sequence was represented as a one-hot tensor. The task was next-character prediction: given a sequence of characters of length 128, the model predicted the next character at each step. Targets were stored as integer indices and training used cross-entropy loss.

Each dataset was split into training, validation, and test portions using an 80/10/10 split. Random subsequences were sampled from the selected split during training and evaluation. This design made it possible to track generalization by evaluating on unseen validation and test text, rather than only reporting training loss. Test loss was converted to bits-per-character by dividing the cross-entropy loss by the natural logarithm of 2. BPC is a useful character-level metric because it gives an interpretable measure of how efficiently the model predicts the next character.

Two model types were compared. The first was a vanilla RNN using `nn.RNNCell`, followed by a linear projection layer to produce logits over the character vocabulary. The second was an LSTM using `nn.LSTMCell`, also followed by a linear output layer. In both cases, the hidden size was set to 128 for the four main controlled experiments. The optimizer was Adam with learning rate 0.005. Each model was trained for 3000 iterations with sequence length 128. Training loss was recorded every 100 iterations, and validation loss was measured every 500 iterations. At the end of each run, the notebook saved the model weights, loss history, generated text samples, and a loss curve plot to the project folders.

In addition to quantitative evaluation, qualitative text generation was performed at three sampling temperatures: 0.5, 1.0, and 1.2. Lower temperature produces more conservative text by concentrating probability mass on the highest-likelihood characters, while higher temperature increases diversity at the cost of coherence. This qualitative component was important because text generation quality is not captured fully by a single scalar metric. A model with slightly lower loss but poor stylistic behavior would still be less convincing than one that produces more natural sentence flow, speaker labels, or punctuation structure.

## Experiments

The core experimental design consisted of four runs with all hyperparameters fixed except for dataset and recurrent architecture. The exact settings were sequence length 128, hidden size 128, learning rate 0.005, and 3000 training iterations. This produced the following controlled comparison:

| Run Name | Dataset | Model | Hidden Size | Seq Len | Iterations | Test Loss | Test BPC |
|---|---|---:|---:|---:|---:|---:|---:|
| `shakespeare_rnn_h128` | Shakespeare | RNN | 128 | 128 | 3000 | 2.1804 | 3.1456 |
| `shakespeare_lstm_h128` | Shakespeare | LSTM | 128 | 128 | 3000 | 1.9429 | 2.8030 |
| `dickens_rnn_h128` | Dickens | RNN | 128 | 128 | 3000 | 2.0080 | 2.8970 |
| `dickens_lstm_h128` | Dickens | LSTM | 128 | 128 | 3000 | 1.7034 | 2.4575 |

**Insert Figure 1 here:** `plots/report_figure_1_performance.png`

**Caption:** `Figure 1. Final test performance across the four core experiments. For both Shakespeare and Dickens, the LSTM achieved lower test loss and lower bits-per-character than the vanilla RNN, with the Dickens LSTM performing best overall.`

The first clear result is that the LSTM outperformed the vanilla RNN on both corpora. On Shakespeare, the RNN achieved a test loss of 2.1804, while the LSTM reduced this to 1.9429. This is an improvement of about 10.9%. The same pattern appeared on Dickens, where the RNN obtained test loss 2.0080 and the LSTM improved to 1.7034, a reduction of about 15.2%. The corresponding BPC values followed the same trend, with lower BPC for the LSTM on both datasets. These results support the expectation that LSTMs handle sequential context more effectively than vanilla RNNs.

This quantitative pattern is also summarized in Figure 1, which makes the architecture and dataset comparisons easy to see at a glance. The figure shows that the LSTM consistently achieves lower final error than the vanilla RNN and that Dickens yields better overall test metrics than Shakespeare under both architectures.

The second major result is that Dickens was easier to model than Shakespeare for both architectures. Comparing the RNN runs, Dickens achieved test loss 2.0080 compared to Shakespeare's 2.1804, which is about 7.9% lower. Comparing the LSTM runs, Dickens achieved 1.7034 while Shakespeare achieved 1.9429, around 12.3% lower. This pattern suggests that the character-level structure of Dickens may be more regular or predictable under the current setup. Shakespeare includes dramatic speaker formatting, many abrupt line breaks, and stylistic variation between speeches, all of which may make next-character prediction more difficult.

The loss histories also support these conclusions. In both datasets, the LSTM reached lower final training and validation losses than the RNN. For Shakespeare, the final recorded validation loss was about 2.1191 for the RNN and 1.8368 for the LSTM. For Dickens, the final validation loss was about 2.0417 for the RNN and 1.7512 for the LSTM. This indicates that the quantitative advantage of the LSTM was not limited to the final test set alone, but was reflected throughout training and validation.

**Insert Figure 2 here:** `plots/report_figure_2_learning_curves.png`

**Caption:** `Figure 2. Training and validation loss curves for the Shakespeare and Dickens experiments. In both datasets, the LSTM converged to lower validation loss than the vanilla RNN, supporting the final test-set results.`

Figure 2 complements the final metric comparison by showing the learning dynamics during training. In both datasets, the LSTM maintains a lower validation-loss trajectory than the vanilla RNN, which strengthens the interpretation that the final performance gain reflects a broader modeling advantage rather than a narrow difference at the end of optimization.

Qualitative samples reinforced the same story. At temperature 0.5, both models generated more stable outputs, but the vanilla RNN often became repetitive and relied heavily on short recurring fragments. For example, the Shakespeare RNN sample repeated short connective patterns such as "and and and" and often lost the broader dramatic structure despite producing speaker-like headings. The Shakespeare LSTM, while still imperfect, produced more convincing line breaks, more word-like sequences, and stronger dialogue-like rhythm. The Dickens RNN produced fragments that resembled English words but often collapsed into noisy or repetitive character chains. By contrast, the Dickens LSTM produced the strongest narrative flow of all four core runs, with better punctuation, more plausible sentence shape, and longer stretches of readable text.

Temperature also had an interpretable effect. At temperature 0.5, the samples were more conservative and readable, but also more repetitive. At temperature 1.0, the outputs became more diverse and often more interesting while still retaining recognizable structure. At temperature 1.2, the samples were more creative but much less stable, with more broken words and abrupt shifts. This pattern is useful for analysis because it shows that text generation quality depends not only on the trained model, but also on the sampling procedure used at inference time.

Overall, the experiments support two strong conclusions. First, LSTM is the better architecture for this project. Second, the choice of corpus matters: Dickens appears easier to model than Shakespeare in this character-level setup. These findings are meaningful even though the models are small compared to modern large-scale language models, because the project isolates the contribution of architecture and dataset style in a controlled setting.

## Conclusion

This project investigated character-level literary text generation using two recurrent architectures, a vanilla RNN and an LSTM, on Shakespeare and Dickens corpora. The results consistently favored the LSTM. Across both datasets, the LSTM achieved lower test loss and lower bits-per-character than the vanilla RNN, and its generated samples showed stronger local coherence, more convincing punctuation, and better preservation of corpus style. The best-performing configuration was the Dickens LSTM, which achieved the lowest overall test loss and the strongest qualitative text generation among the four core runs.

The dataset comparison was also informative. Dickens was easier to model than Shakespeare for both architectures, suggesting that literary form and formatting conventions affect character-level prediction difficulty. Shakespeare’s speaker labels, dramatic structure, and abrupt shifts may present a more challenging modeling problem than the more narrative flow found in Dickens. This observation gives the project a second layer of analysis beyond simply comparing architectures.

There are several limitations to this work. First, the models were trained with a relatively small hidden size and a modest training budget. Larger hidden sizes, more layers, or longer training could improve performance. Second, the project used only one Dickens work and one Shakespeare corpus rather than multiple corpora from each author. Third, evaluation was limited to loss, BPC, and qualitative inspection, rather than including broader human evaluation or more advanced text statistics.

Future work could extend the project in several useful directions. One natural extension would be to compare hidden sizes such as 128 versus 256 under the LSTM architecture. Another would be to include a GRU model to test whether it provides a middle ground between RNN simplicity and LSTM performance. It would also be interesting to evaluate more corpora with distinct styles, such as poetry, legal text, or technical writing, in order to better understand how writing style changes character-level modeling difficulty. Even within the limited scope of this project, however, the experiments clearly demonstrate that recurrent architecture choice matters and that LSTM provides a measurable advantage for character-level literary text generation.

## References

1. Hochreiter, S., and Schmidhuber, J. “Long Short-Term Memory.” *Neural Computation*, 1997.
2. Karpathy, A. “The Unreasonable Effectiveness of Recurrent Neural Networks.” 2015.
3. PyTorch Documentation. Recurrent modules and tensor operations used in training and sampling.
4. Dickens, C. *Great Expectations*. Project Gutenberg plain-text edition.
5. Shakespeare corpus used in course homework materials.

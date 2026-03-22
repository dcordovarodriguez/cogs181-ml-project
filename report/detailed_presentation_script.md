# Detailed Presentation Script

## What framework did I use?

For the machine learning part of the project, the primary framework is **PyTorch**. That is the framework used to build, train, evaluate, and sample from both the RNN and LSTM models. The project also uses:

- `matplotlib` for plotting training curves and summary figures
- standard Python libraries such as `json`, `math`, and `pathlib` for preprocessing and saving outputs

So if you are asked what framework the project uses, the clean answer is:

`This project was implemented in PyTorch, with matplotlib used for visualization.`

## 4-5 Minute Script

### Slide 1: Title

Hello everyone. My project is called **Character-Level Text Generation on Shakespeare and Dickens Using RNN and LSTM Models**. This was my final project for COGS 181 under Option 2, which focuses on character-level recurrent neural networks. I implemented the entire project in PyTorch and compared two recurrent architectures, a vanilla RNN and an LSTM, on two literary datasets: Shakespeare and Charles Dickens.

### Slide 2: Motivation

The motivation for this project was to better understand sequence modeling in a setting where the strengths and weaknesses of the models are easy to observe. In character-level language modeling, the model must learn spelling, punctuation, line breaks, formatting, and longer-range structure directly from raw text. That makes it a useful benchmark for studying recurrent neural networks.

I also wanted to compare two different literary styles. Shakespeare is dialogue-heavy and includes speaker labels and dramatic formatting, while Dickens is more narrative and sentence-based. Because of that contrast, this project can analyze both architecture differences and dataset differences.

### Slide 3: Research Questions

This project was guided by two main questions.

First, does an LSTM outperform a vanilla RNN for character-level text generation when both are trained under the same conditions?

Second, does dataset style affect how difficult the modeling task is?

To answer these questions, I ran controlled experiments where the architecture and the corpus were the main variables, while the rest of the training setup stayed fixed.

### Slide 4: Method

For preprocessing, I built the character vocabulary directly from each dataset rather than using a fixed character set. I represented each input sequence as one-hot character vectors, and the task was next-character prediction. Each model used a sequence length of 128, hidden size 128, Adam optimizer with learning rate 0.005, and 3000 training iterations.

Each corpus was split into 80 percent training, 10 percent validation, and 10 percent test. For evaluation, I used test loss, bits-per-character, and qualitative text generation at temperatures 0.5, 1.0, and 1.2.

### Slide 5: Experimental Setup

I ran four main experiments:

1. Shakespeare with a vanilla RNN
2. Shakespeare with an LSTM
3. Dickens with a vanilla RNN
4. Dickens with an LSTM

This design kept the training conditions fixed so that the main differences came from architecture and dataset choice.

### Slide 6: Quantitative Results

Now moving to the results, the most important conclusion is that the LSTM outperformed the vanilla RNN on both datasets.

On Shakespeare, the RNN achieved test loss 2.1804 and test bits-per-character 3.1456, while the LSTM improved to test loss 1.9429 and test BPC 2.8030.

On Dickens, the RNN achieved test loss 2.0080 and test BPC 2.8970, while the LSTM improved to test loss 1.7034 and test BPC 2.4575.

So the best model overall was the Dickens LSTM.

When talking about Figure 1, say:

“Figure 1 summarizes the final test performance across all four runs. It clearly shows that the LSTM performs better than the vanilla RNN on both datasets, and it also shows that Dickens is easier to model than Shakespeare under both architectures.”

### Slide 7: Training Dynamics

The loss curves support the same conclusion. In both datasets, the LSTM converged to lower validation loss than the vanilla RNN. That means the improvement is not just a final test-set coincidence. It appears throughout training and reflects a more stable learning process.

When talking about Figure 2, say:

“Figure 2 shows the training and validation loss curves. In both corpora, the LSTM maintains a lower validation-loss trajectory than the RNN, which supports the final test-set results.”

### Slide 8: Qualitative Results

The generated text also matched the quantitative findings. At temperature 0.5, the outputs were more stable and readable, but more repetitive. At temperature 1.0, the samples were more balanced. At temperature 1.2, the outputs became more diverse but also noisier.

The RNN samples tended to repeat short phrases or collapse into unstable loops. The LSTM samples showed better local coherence, more plausible punctuation, and stronger stylistic structure. The Dickens LSTM produced the strongest narrative flow overall, while the Shakespeare LSTM preserved dialogue-like formatting better than the Shakespeare RNN.

### Slide 9: Conclusion

In conclusion, this project shows that the LSTM is the stronger recurrent architecture for character-level literary text generation in this setting. It achieved lower test loss and lower bits-per-character than the vanilla RNN on both datasets. The results also show that dataset style matters, because Dickens was consistently easier to model than Shakespeare.

If I extended this project, I would compare larger hidden sizes such as 256, add a GRU baseline, and evaluate more types of text. Thank you.

## Very Short Backup Version

Hi everyone. My project compares character-level RNN and LSTM models on Shakespeare and Dickens using PyTorch. I trained four controlled experiments: RNN and LSTM on each dataset, with the same sequence length, hidden size, optimizer, and training budget.

The main result is that LSTM beat the vanilla RNN on both datasets. On Shakespeare, test loss improved from 2.1804 to 1.9429. On Dickens, it improved from 2.0080 to 1.7034. The best model overall was the Dickens LSTM. I also found that Dickens was easier to model than Shakespeare under both architectures.

Figure 1 shows the final test performance, and Figure 2 shows that the LSTM also had lower validation loss during training. The qualitative samples matched this pattern, with the LSTM producing more coherent text than the RNN. Overall, the project supports the conclusion that LSTM is the stronger architecture for this task. Thank you.

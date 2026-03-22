# 3-5 Minute Presentation Script

## Main Version

### Slide 1: Title

Hello everyone. My project is called **Character-Level Text Generation on Shakespeare and Dickens Using RNN and LSTM Models**. This was my COGS 181 final project for Option 2. I implemented the models in PyTorch and compared a vanilla recurrent neural network, or RNN, with a long short-term memory network, or LSTM, on two literary datasets: Shakespeare and Charles Dickens.

### Slide 2: Motivation

The motivation for this project was to study sequence modeling in a setting where model strengths and weaknesses are easy to see. In character-level language modeling, the network has to learn everything directly from raw text, including spelling, punctuation, line breaks, formatting, and longer-range structure. I also wanted to compare two different literary styles. Shakespeare is dialogue-heavy and includes speaker labels and abrupt formatting changes, while Dickens is more narrative and sentence-based. This made it possible to compare both architecture effects and dataset effects.

### Slide 3: Method

For preprocessing, I built the vocabulary directly from the characters appearing in each dataset. I converted the text into one-hot character sequences and trained each model to predict the next character. Both models used sequence length 128, hidden size 128, Adam optimizer with learning rate 0.005, and 3000 training iterations. I split each dataset into 80 percent training, 10 percent validation, and 10 percent test. For evaluation, I used test loss, bits-per-character, and qualitative text samples generated at temperatures 0.5, 1.0, and 1.2.

### Slide 4: Experimental Setup

I ran four controlled experiments:

1. Shakespeare with a vanilla RNN  
2. Shakespeare with an LSTM  
3. Dickens with a vanilla RNN  
4. Dickens with an LSTM

The key idea was to keep the training setup fixed so that the main variables were only the architecture and the dataset.

### Slide 5: Quantitative Results

These are the final results.

On Shakespeare, the RNN achieved test loss 2.1804 and test BPC 3.1456, while the LSTM improved to test loss 1.9429 and test BPC 2.8030. On Dickens, the RNN achieved test loss 2.0080 and test BPC 2.8970, while the LSTM improved to test loss 1.7034 and test BPC 2.4575.

So the first major conclusion is that the LSTM outperformed the vanilla RNN on both datasets. The second major conclusion is that Dickens was easier to model than Shakespeare under both architectures.

When speaking to **Figure 1**, say:

“Figure 1 summarizes the final performance across the four runs. The visual makes it easy to see that LSTM is better than RNN on both datasets, and that Dickens has lower error than Shakespeare in both cases.”

### Slide 6: Training Dynamics

The loss curves support the same conclusion. In both datasets, the LSTM converged to lower validation loss than the vanilla RNN. That means the improvement was not just a single test-set result at the end of training. It was visible throughout the learning process.

When speaking to **Figure 2**, say:

“Figure 2 shows that the LSTM maintains a better validation-loss trajectory during training on both corpora, which supports the final performance comparison.”

### Slide 7: Qualitative Findings

The generated text matched the quantitative results. At lower temperature, the outputs were more stable but also more repetitive. At higher temperature, they became more diverse but noisier. The RNN samples often repeated short phrases or collapsed into unstable loops, while the LSTM samples showed better word structure, punctuation, and style. The Dickens LSTM produced the strongest narrative flow, and the Shakespeare LSTM preserved dialogue-like structure better than the Shakespeare RNN.

### Slide 8: Conclusion

In summary, this project shows that LSTMs provide a clear advantage over vanilla RNNs for character-level literary text generation. The best overall model was the Dickens LSTM, and the dataset comparison suggests that corpus style affects modeling difficulty. If I extended this project, I would compare hidden sizes such as 128 versus 256, add a GRU baseline, and evaluate more text domains. Thank you.

## Shorter 2-3 Minute Version

Hello everyone. My project compares character-level RNN and LSTM models on Shakespeare and Dickens using PyTorch. I trained four models total: RNN and LSTM on each dataset, with the same sequence length, hidden size, optimizer, and training budget.

The main result is that LSTM beat vanilla RNN on both datasets. On Shakespeare, test loss improved from 2.1804 to 1.9429. On Dickens, it improved from 2.0080 to 1.7034. The best model overall was the Dickens LSTM. I also found that Dickens was easier to model than Shakespeare under both architectures, probably because Shakespeare has more difficult formatting and dialogue structure.

Figure 1 shows the final comparison across the four runs, and Figure 2 shows that the LSTM also had better validation-loss curves during training. The qualitative samples followed the same trend: RNN outputs were more repetitive, while LSTM outputs had better coherence and punctuation. Overall, the project supports the conclusion that LSTM is the stronger recurrent architecture for character-level literary text generation. Thank you.

## Speaking Notes

- Keep the full version to about 4 minutes.
- If time is short, skip detailed hyperparameters and move quickly to the results.
- Do not read the numbers too slowly; group them by dataset.
- Spend most of your time on the two findings:
  - LSTM beats RNN
  - Dickens is easier than Shakespeare

from pathlib import Path
import json

import matplotlib.pyplot as plt
import numpy as np


PROJECT_ROOT = Path("/Users/diegocordova/Desktop/COGS181/COGS181_Final_Project")
RESULTS_DIR = PROJECT_ROOT / "results"
PLOTS_DIR = PROJECT_ROOT / "plots"

RUNS = [
    ("shakespeare_rnn_h128", "Shakespeare", "RNN"),
    ("shakespeare_lstm_h128", "Shakespeare", "LSTM"),
    ("dickens_rnn_h128", "Dickens", "RNN"),
    ("dickens_lstm_h128", "Dickens", "LSTM"),
]

COLORS = {
    "RNN": "#C96A3D",
    "LSTM": "#2A7F62",
}


def load_data():
    summaries = {}
    histories = {}
    for run_name, _, _ in RUNS:
        with open(RESULTS_DIR / f"{run_name}_summary.json", "r", encoding="utf-8") as f:
            summaries[run_name] = json.load(f)
        with open(RESULTS_DIR / f"{run_name}_history.json", "r", encoding="utf-8") as f:
            histories[run_name] = json.load(f)
    return summaries, histories


def add_bar_labels(ax, bars):
    for bar in bars:
        height = bar.get_height()
        ax.annotate(
            f"{height:.3f}",
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
        )


def plot_performance_comparison(summaries):
    datasets = ["Shakespeare", "Dickens"]
    x = np.arange(len(datasets))
    width = 0.34

    rnn_loss = [
        summaries["shakespeare_rnn_h128"]["test_loss"],
        summaries["dickens_rnn_h128"]["test_loss"],
    ]
    lstm_loss = [
        summaries["shakespeare_lstm_h128"]["test_loss"],
        summaries["dickens_lstm_h128"]["test_loss"],
    ]

    rnn_bpc = [
        summaries["shakespeare_rnn_h128"]["test_bpc"],
        summaries["dickens_rnn_h128"]["test_bpc"],
    ]
    lstm_bpc = [
        summaries["shakespeare_lstm_h128"]["test_bpc"],
        summaries["dickens_lstm_h128"]["test_bpc"],
    ]

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))

    bars1 = axes[0].bar(x - width / 2, rnn_loss, width, label="RNN", color=COLORS["RNN"])
    bars2 = axes[0].bar(x + width / 2, lstm_loss, width, label="LSTM", color=COLORS["LSTM"])
    axes[0].set_title("Test Loss by Dataset and Architecture")
    axes[0].set_ylabel("Test Loss")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(datasets)
    axes[0].legend(frameon=False)
    axes[0].grid(axis="y", alpha=0.25)
    add_bar_labels(axes[0], bars1)
    add_bar_labels(axes[0], bars2)

    bars3 = axes[1].bar(x - width / 2, rnn_bpc, width, label="RNN", color=COLORS["RNN"])
    bars4 = axes[1].bar(x + width / 2, lstm_bpc, width, label="LSTM", color=COLORS["LSTM"])
    axes[1].set_title("Bits-per-Character by Dataset and Architecture")
    axes[1].set_ylabel("Test BPC")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(datasets)
    axes[1].legend(frameon=False)
    axes[1].grid(axis="y", alpha=0.25)
    add_bar_labels(axes[1], bars3)
    add_bar_labels(axes[1], bars4)

    fig.suptitle("Figure 1. Final performance comparison across the four core runs", fontsize=13, y=1.02)
    fig.tight_layout()

    out_path = PLOTS_DIR / "report_figure_1_performance.png"
    fig.savefig(out_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out_path


def plot_learning_curves(histories):
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8), sharey=True)

    dataset_runs = {
        "Shakespeare": ("shakespeare_rnn_h128", "shakespeare_lstm_h128"),
        "Dickens": ("dickens_rnn_h128", "dickens_lstm_h128"),
    }

    for ax, (dataset_name, (rnn_run, lstm_run)) in zip(axes, dataset_runs.items()):
        for run_name, label in [(rnn_run, "RNN"), (lstm_run, "LSTM")]:
            history = histories[run_name]
            ax.plot(
                history["train_iters"],
                history["train_loss"],
                color=COLORS[label],
                linewidth=2,
                alpha=0.9,
                label=f"{label} train",
            )
            ax.plot(
                history["val_iters"],
                history["val_loss"],
                color=COLORS[label],
                linewidth=2,
                linestyle="--",
                marker="o",
                markersize=4,
                label=f"{label} val",
            )

        ax.set_title(dataset_name)
        ax.set_xlabel("Iteration")
        ax.grid(alpha=0.25)

    axes[0].set_ylabel("Cross-Entropy Loss")
    axes[1].legend(frameon=False, fontsize=8, loc="upper right")
    fig.suptitle("Figure 2. Training and validation loss curves for RNN vs LSTM", fontsize=13, y=1.02)
    fig.tight_layout()

    out_path = PLOTS_DIR / "report_figure_2_learning_curves.png"
    fig.savefig(out_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return out_path


def main():
    summaries, histories = load_data()
    fig1 = plot_performance_comparison(summaries)
    fig2 = plot_learning_curves(histories)
    print(fig1)
    print(fig2)


if __name__ == "__main__":
    main()

"""Generate time, accuracy, and GPU-memory comparison charts."""

import pandas as pd
import matplotlib.pyplot as plt


def main():
    df = pd.read_csv("results.csv")
    print("Experiment Results:")
    print(df)

    labels = df["mode"] + "_BS" + df["batch_size"].astype(str)
    charts = [
        ("avg_epoch_s", "Average Epoch Time Comparison",
         "Average epoch time (seconds)", "epoch_time_comparison.png"),
        ("final_acc", "Final Accuracy Comparison",
         "Accuracy (%)", "accuracy_comparison.png"),
        ("peak_mem_mb", "GPU Memory Usage Comparison",
         "GPU memory (MB)", "gpu_memory_comparison.png"),
    ]

    for column, title, ylabel, filename in charts:
        plt.figure()
        plt.bar(labels, df[column])
        plt.title(title)
        plt.xlabel("Experiment")
        plt.ylabel(ylabel)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(filename, dpi=160)
        plt.close()
        print(f"Saved {filename}")


if __name__ == "__main__":
    main()

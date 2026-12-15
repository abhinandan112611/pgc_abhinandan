"""Compare AMP training with batch sizes 64, 128, and 256."""

from lab_common import run_experiment, save_result


def main():
    batch_sizes = [64, 128, 256]
    print("=" * 50)
    print("Experiment 8: AMP Batch Size Comparison")
    print("Batch sizes:", batch_sizes)
    print("Epochs: 5")
    print("=" * 50)

    results = []
    for batch_size in batch_sizes:
        print(f"\nRunning AMP with batch size {batch_size}")
        result = run_experiment(use_amp=True, batch_size=batch_size, epochs=5)
        print("Result:", result)
        save_result(result)
        results.append(result)

    print("\nFINAL BATCH SIZE COMPARISON")
    for result in results:
        print(
            f"Batch Size: {result['batch_size']} | "
            f"Avg Epoch Time: {result['avg_epoch_s']} sec | "
            f"Accuracy: {result['final_acc']}% | "
            f"GPU Memory: {result['peak_mem_mb']} MB"
        )
    print("\nResults saved to results.csv")


if __name__ == "__main__":
    main()

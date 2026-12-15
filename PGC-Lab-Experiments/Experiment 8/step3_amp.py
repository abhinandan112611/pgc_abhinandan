"""Run Automatic Mixed Precision training with batch size 128."""

from lab_common import run_experiment, save_result


def main():
    print("=" * 50)
    print("Experiment 8: Mixed Precision Training (AMP)")
    print("Mode: AMP | Batch size: 128 | Epochs: 5")
    print("=" * 50)

    result = run_experiment(use_amp=True, batch_size=128, epochs=5)
    print("\nAMP experiment results:")
    print(result)
    save_result(result)
    print("\nResults saved to results.csv")


if __name__ == "__main__":
    main()

"""Run the FP32 baseline using the shared Experiment 8 training pipeline."""

from lab_common import run_experiment, save_result


def main():
    print("Training mode: FP32")
    result = run_experiment(use_amp=False, batch_size=128, epochs=5)
    print("FP32 experiment results:")
    print(result)
    save_result(result)
    print("FP32 results saved to results.csv")


if __name__ == "__main__":
    main()

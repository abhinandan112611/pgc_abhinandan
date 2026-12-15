from lab_common import run_experiment, save_result


def main():
    result = run_experiment(use_amp=False, batch_size=128)
    print(result)
    save_result(result)


if __name__ == "__main__":
    main()

from dl_lib.perceptron.datasets import create_dataset
from dl_lib.perceptron.functional import initialize_weights


def main() -> int:
    print(f"Dataset: {create_dataset(6)}",
          f"initialize_weights(0, 100, 1): {initialize_weights(0, 100, 1)}",
          f"initialize_weights(0, 100, 1): {initialize_weights(0, 10, 1)}",
          sep="\n")
    return 0
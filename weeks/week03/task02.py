import numpy as np

from dl_lib.losses.functional import mse
from dl_lib.perceptron.datasets import create_dataset
from dl_lib.perceptron.functional import forward, initialize_weights


def main() -> int:
    ds = create_dataset(6)
    w = initialize_weights(0, 10, 1, seed=18)
    inputs, true = np.array([x[0] for x in ds]), np.array([x[1] for x in ds])
    pred = np.array([forward(x, w) for x in inputs])
    print(pred)
    MSE = mse(true, pred)
    print(f"Dataset: {ds}",
        f"w: {w[0]}",
        f"MSE: {MSE}",
        "",
        sep="\n")

    print("Perturbing w:")
    e = -0.002
    for i in range(4):
        w += e
        pred = np.array([forward(x, w) for x in inputs])
        MSE = mse(true, pred)
        print(f"w + ({'+' if e > 0 else ''}{e}) -> w={w[0]}, MSE: {MSE}")
        e += 0.001 if i != 1 else 0.002

    w -= MSE
    return 0
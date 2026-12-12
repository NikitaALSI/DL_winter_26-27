import numpy as np

from dl_lib.losses.functional import mse
from dl_lib.perceptron.datasets import create_dataset
from dl_lib.perceptron.functional import (
    forward,
    gradient_descent_step,
    initialize_weights,
    numerical_gradient,
)


def main() -> int:
    ds = create_dataset(6)
    w = initialize_weights(0, 10, 1, seed=18)
    inputs, true = np.array([x[0] for x in ds]), np.array([x[1] for x in ds])
    pred = np.array([forward(x, w) for x in inputs])
    MSE = mse(true, pred)
    num_grad = numerical_gradient(lambda w: forward(true, w), w)
    new_w = gradient_descent_step(w, num_grad, learning_rate=1)
    new_pred = np.array([forward(x, new_w) for x in inputs])
    print(
        f"Loss before update: {MSE}",
        f"Numerical gradient: {num_grad}",
        f"w after substracting the raw gradient: w={new_w}, loss={mse(true, new_pred)}",
        sep="\n")
    
    new_w = gradient_descent_step(w, num_grad, learning_rate=0.01)
    new_pred = np.array([forward(x, new_w) for x in inputs])
    print(
        f"w after one step with learning_rate=0.001: w={new_w}, loss={mse(true, new_pred)}",
        "",
        sep="\n")

    print(f"Loss before update: {MSE}")
    for i in range(1, 31):
        grad = numerical_gradient(lambda w: forward(true, w), w)
        w = gradient_descent_step(w, grad, learning_rate=0.005)
        pred = np.array([forward(x, w) for x in inputs])
        MSE = mse(true, pred)
        print(f"epoch  {i}: w={w[0]}, loss={MSE}")
    return 0
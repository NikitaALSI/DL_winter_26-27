from collections.abc import Callable

import numpy as np


def initialize_weights(low: float, high: float, size: int, seed: int=1) -> np.ndarray:
    np.random.seed(seed)
    return np.random.uniform(low, high, size)

def forward(inputs: np.ndarray, weights: np.ndarray, bias=0.0, activation: Callable=lambda x: x) -> float:
    return activation((inputs * weights).sum() + bias)

def numerical_gradient(loss_f: Callable, params: np.ndarray) -> np.ndarray:
    new_parameters = []
    for i, x in enumerate(params.flatten()):
        plus = params.flatten().copy()
        plus[i,] = x + 0.01
        minus = params.flatten().copy()
        minus[i,] = x - 0.01
        new_parameters += [(loss_f(plus.reshape(params.shape)) - loss_f(minus.reshape(params.shape))) / (2 * 0.01)]
    return np.array([new_parameters ]).reshape(params.shape)

def gradient_descent_step(parameters: np.ndarray, gradients: np.ndarray, learning_rate) -> np.ndarray:
    return parameters - (learning_rate * gradients)

    

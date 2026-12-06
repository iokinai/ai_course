"""Градиентный спуск для y = b + w*x, loss = MSE."""

import numpy as np
from src.mse import mse


def gradient_descent(x, y, lr, n_epochs, w0=0.0, b0=0.0):
    """Возвращает w, b, losses, w_history, b_history.

    Истории включают старт (w0, b0) до первого шага.
    losses содержит MSE после каждой эпохи.
    """
    losses, w_history, b_history = [], [], []

    w, b = w0, b0
    y_pred = b + w * x
    error = y_pred - y
    w_history.append(w)
    b_history.append(b)


    for _ in range(n_epochs):
        dw = (2 / len(x)) * np.sum(error * x)
        db = (2 / len(x)) * np.sum(error)

        w = w - lr * dw
        b = b - lr * db

        y_pred = b + w * x
        mse_after = mse(y, y_pred)
        error = y_pred - y

        w_history.append(w)
        b_history.append(b)
        losses.append(mse_after)

    return w, b, losses, w_history, b_history

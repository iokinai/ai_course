"""Полный цикл бинарной классификации с вероятностным выходом модели."""

import math

import torch


def train(model, X_train, y_train, X_val, y_val, epochs, lr, criterion, seed=None):
    """Вернуть (model, train_history, val_history).

    Обе history: списки accuracy после каждой эпохи, длина epochs.
    model(X) уже возвращает вероятность; sigmoid здесь не добавляется.
    Функция обучает переданный объект без переинициализации параметров.
    """
    assert isinstance(epochs, int) and not isinstance(epochs, bool)
    assert epochs > 0
    assert isinstance(lr, (int, float)) and not isinstance(lr, bool)
    assert math.isfinite(lr) and lr > 0
    assert y_train.shape == (X_train.shape[0], 1)
    assert y_val.shape == (X_val.shape[0], 1)
    assert X_train.shape[0] > 0 and X_val.shape[0] > 0
    assert y_train.dtype == y_val.dtype == torch.float32

    if seed is not None:
        torch.manual_seed(seed)

    model.eval()
    with torch.no_grad():
        p = model(X_train)
        assert p.shape == y_train.shape
        p_val = model(X_val)
        assert p_val.shape == y_val.shape
    model.train()

    optimizer = torch.optim.SGD(
        model.parameters(), lr=lr, momentum=0.0, weight_decay=0.0,
    )
    train_history, val_history = [], []

    for epoch in range(epochs):
        model.train()
        optimizer.zero_grad(set_to_none=True)
        p = model(X_train)
        assert p.shape == y_train.shape
        loss = criterion(p, y_train)
        assert torch.isfinite(loss).item()
        loss.backward()
        optimizer.step()

        model.eval()
        with torch.no_grad():
            p_train = model(X_train)
            p_val = model(X_val)
        for probs, targets in ((p_train, y_train), (p_val, y_val)):
            assert probs.shape == targets.shape
            assert torch.isfinite(probs).all().item()
            assert ((probs >= 0) & (probs <= 1)).all().item()

        train_history.append(
            ((p_train >= 0.5) == (y_train >= 0.5)).float().mean().item()
        )
        val_history.append(
            ((p_val >= 0.5) == (y_val >= 0.5)).float().mean().item()
        )

    return model, train_history, val_history

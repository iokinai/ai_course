"""Единая точка стратифицированного разбиения train/test на весь семестр."""

import json
from pathlib import Path

from sklearn.model_selection import train_test_split


def make_split(df, seed, text_col, label_col, test_size=0.2):
    """Стратифицированное разбиение. Одна точка входа на весь семестр."""
    X = df[text_col]
    y = df[label_col]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=test_size,
        stratify=y,
        random_state=seed,
    )
    return X_train, X_test, y_train, y_test


def save_split_info(path, seed, text_col, label_col, test_size, X_train, X_test):
    """Сохраняет параметры разбиения — на них опираются будущие практики."""
    info = {
        "seed": seed,
        "text_col": text_col,
        "label_col": label_col,
        "test_size": test_size,
        "train_size": len(X_train),
        "test_size_actual": len(X_test),
    }
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False, indent=2)

"""Единая функция расчёта метрик — используется всеми последующими практиками."""

from sklearn.metrics import accuracy_score, f1_score


def evaluate(y_true, y_pred) -> dict:
    """Возвращает {'accuracy': ..., 'macro_f1': ...}. Одна точка расчёта на весь семестр."""
    accuracy = accuracy_score(y_true, y_pred)
    macro_f1 = f1_score(y_true, y_pred, average="macro")
    return {"accuracy": accuracy, "macro_f1": macro_f1}

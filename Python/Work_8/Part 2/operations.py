"""Арифметические операции калькулятора."""

def add(a: float, b: float) -> float:
    """Сумма."""
    return a + b

def subtract(a: float, b: float) -> float:
    """Разность."""
    return a - b

def multiply(a: float, b: float) -> float:
    """Произведение."""
    return a * b

def divide(a: float, b: float) -> float:
    """Деление с проверкой деления на ноль."""
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b

def power(base: float, exponent: float) -> float:
    """Возведение в степень."""
    if base < 0 and not float(exponent).is_integer():
        raise ValueError(
            "Отрицательное основание с дробным показателем "
            "даёт комплексный результат"
        )
    return base ** exponent

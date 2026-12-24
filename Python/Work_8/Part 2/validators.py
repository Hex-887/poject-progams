"""Проверка и преобразование пользовательского ввода."""

def parse_number(text: str) -> float:
    """Преобразует строку в число (поддерживает пробелы, +, -, запятые), иначе — ValueError."""
    clean = text.strip().replace(",", ".")
    if clean == "":
        raise ValueError("Пустой ввод вместо числа")
    try:
        return float(clean)
    except ValueError:
        raise ValueError(f"'{text}' не является числом")

def parse_operation(text: str) -> str:
    """Проверяет, что операция поддерживается."""
    allowed = {"+", "-", "*", "/", "^"}
    clean = text.strip()
    if clean not in allowed:
        raise ValueError(
            f"Неизвестная операция '{clean}'. "
            f"Доступно: {', '.join(sorted(allowed))}"
        )
    return clean

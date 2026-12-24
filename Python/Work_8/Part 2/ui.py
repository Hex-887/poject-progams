"""Консольный интерфейс калькулятора."""

from operations import add, subtract, multiply, divide, power
from validators import parse_number, parse_operation

OPERATIONS = {
    "+": ("Сумма", add),
    "-": ("Разность", subtract),
    "*": ("Произведение", multiply),
    "/": ("Деление", divide),
    "^": ("Степень", power),
}

def show_menu() -> None:
    print("\n=== Инженерный калькулятор (Модульная версия) ===")
    print("Операции:")
    for symbol, (name, _) in OPERATIONS.items():
        print(f"  {symbol} — {name}")
    print("  q — выход")

def run_once() -> bool:
    """Выполняет один цикл. Возвращает False, если нужен выход."""
    op = input("\nОперация: ").strip().lower()

    match op:
        case "q" | "exit" | "выход" | "0":
            print("Выход из программы.")
            return False
        case _:
            try:
                op = parse_operation(op)
                a = parse_number(input("Первое число: "))
                b = parse_number(input("Второе число: "))

                _, func = OPERATIONS[op]
                result = func(a, b)
                print(f"Результат: {round(result, 6):g}")
            except ValueError as e:
                print(f"Ошибка: {e}")
            return True

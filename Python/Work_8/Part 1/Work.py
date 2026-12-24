import math

# ==========================================
# ФУНКЦИИ ДЛЯ ЗАДАНИЯ №1 (ИНЖЕНЕРНЫЙ КАЛЬКУЛЯТОР)
# ==========================================

def calc_ohm_law(u: float, r: float) -> float:
    """Сила тока по закону Ома: I = U / R (А)."""
    if r == 0:
        raise ValueError("Сопротивление R не может быть равно 0.")
    return u / r

def calc_kinetic_energy(m: float, v: float) -> float:
    """Кинетическая энергия: E = (m * v^2) / 2 (Дж)."""
    return (m * (v ** 2)) / 2

def calc_pressure(f: float, s: float) -> float:
    """Давление: P = F / S (Па)."""
    if s == 0:
        raise ValueError("Площадь S не может быть равна 0.")
    return f / s

def calc_resistance(rho: float, l: float, s: float) -> float:
    """Сопротивление проводника: R = (rho * l) / S (Ом)."""
    if s == 0:
        raise ValueError("Площадь поперечного сечения S не может быть равна 0.")
    return (rho * l) / s

def calc_frequency(t_period: float) -> float:
    """Частота колебаний: v = 1 / T (Гц)."""
    if t_period == 0:
        raise ValueError("Период колебаний T не может быть равен 0.")
    return 1 / t_period

def calc_density(m: float, v: float) -> float:
    """Плотность вещества: p = m / V (кг/м^3)."""
    if v == 0:
        raise ValueError("Объем V не может быть равен 0.")
    return m / v

def calc_power(u: float, i: float) -> float:
    """Электрическая мощность: P = U * I (Вт)."""
    return u * i

def read_float(prompt: str) -> float:
    """Умный ввод: убирает пробелы, меняет ',' на '.', понимает '+' и '-'."""
    while True:
        raw = input(prompt).strip().replace(",", ".")
        if raw == "":
            print("Пустой ввод. Пожалуйста, введите число.")
            continue
        try:
            return float(raw)
        except ValueError:
            print(f"Ошибка: '{raw}' не является числом. Попробуйте снова.")

# ==========================================
# ФУНКЦИИ ДЛЯ ЗАДАНИЯ №2 (ВЫРАЖЕНИЯ И ТАБЛИЦА 1)
# ==========================================

def F_block(x: float, z: float, n: int, t: float) -> float:
    """Прототип повторяющегося блока: sqrt(x^2 - z^2 + sin^n(x)) + t^2."""
    under_root = (x ** 2) - (z ** 2) + (math.sin(x) ** n)
    if under_root < 0:
        raise ValueError(f"Подкоренное выражение отрицательно ({under_root:.4f}).")
    return math.sqrt(under_root) + (t ** 2)

def calc_variant_2(a: float, b: float, c: float) -> float:
    """Функция пользователя Z для Варианта 2 из Таблицы 1."""
    inner_top = a / math.sin(b)
    if inner_top < 0:
        raise ValueError("В числителе корень из отрицательного числа (a / sin(b) < 0).")
    numerator = a + 2 * a * b - math.sqrt(inner_top)

    inner_bot = b / math.sin(c)
    if inner_bot < 0:
        raise ValueError("В знаменателе внутренний корень из отрицательного числа (b / sin(c) < 0).")
    under_bot = b + 2 * b * c - math.sqrt(inner_bot)
    if under_bot <= 0:
        raise ValueError("Знаменатель равен нулю или под корнем отрицательное число.")

    return 3.6 - (numerator / math.sqrt(under_bot))

# ==========================================
# ГЛАВНОЕ МЕНЮ РАБОТЫ (ЧЕРЕЗ MATCH / CASE)
# ==========================================

print("=== ПРАКТИЧЕСКАЯ РАБОТА №8 (ЧАСТЬ 1): СОЗДАНИЕ ФУНКЦИЙ ===")
print("1 — Задание №1: Инженерный калькулятор (циклическое меню)")
print("2 — Задание №2 (часть 1): Вычисление y через функцию F(x, z, n)")
print("3 — Задание №2 (часть 2): Таблица 1 — Вариант 2 (вычисление Z)")

choice = input("\nВыберите пункт (1-3): ").strip().lower()

match choice:
    case "1":
        while True:
            print("\n--- ИНЖЕНЕРНЫЙ КАЛЬКУЛЯТОР ---")
            print("1 — Закон Ома (сила тока I)")
            print("2 — Кинетическая энергия (E)")
            print("3 — Давление (P)")
            print("4 — Сопротивление проводника (R)")
            print("5 — Частота колебаний (v)")
            print("6 — Плотность вещества (p)")
            print("7 — Электрическая мощность (P)")
            print("0 — Выход из калькулятора")

            cmd = input("Выберите расчет (0-7): ").strip().lower()

            try:
                match cmd:
                    case "0" | "exit" | "q" | "выход":
                        print("Завершение работы калькулятора.")
                        break
                    case "1":
                        u = read_float("Введите напряжение U (В): ")
                        r = read_float("Введите сопротивление R (Ом): ")
                        print(f"Результат: I = {round(calc_ohm_law(u, r), 4)} А")
                    case "2":
                        m = read_float("Введите массу m (кг): ")
                        v = read_float("Введите скорость v (м/с): ")
                        print(f"Результат: E = {round(calc_kinetic_energy(m, v), 4)} Дж")
                    case "3":
                        f = read_float("Введите силу F (Н): ")
                        s = read_float("Введите площадь S (м^2): ")
                        print(f"Результат: P = {round(calc_pressure(f, s), 4)} Па")
                    case "4":
                        rho = read_float("Введите удельное сопротивление rho (Ом*м): ")
                        l = read_float("Введите длину проводника l (м): ")
                        s = read_float("Введите площадь сечения S (м^2): ")
                        print(f"Результат: R = {round(calc_resistance(rho, l, s), 4)} Ом")
                    case "5":
                        t_per = read_float("Введите период колебаний T (с): ")
                        print(f"Результат: v = {round(calc_frequency(t_per), 4)} Гц")
                    case "6":
                        m = read_float("Введите массу m (кг): ")
                        v = read_float("Введите объем V (м^3): ")
                        print(f"Результат: p = {round(calc_density(m, v), 4)} кг/м^3")
                    case "7":
                        u = read_float("Введите напряжение U (В): ")
                        i = read_float("Введите силу тока I (А): ")
                        print(f"Результат: P = {round(calc_power(u, i), 4)} Вт")
                    case _:
                        print("Неизвестный пункт меню. Введите число от 0 до 7.")
            except ValueError as err:
                print("Ошибка вычисления:", err)

    case "2":
        print("\nВычисление y = F(a, b, 2) / F(c, a, 3) + F(b, a, 4)")
        a = read_float("Введите a: ")
        b = read_float("Введите b: ")
        c = read_float("Введите c: ")
        t = read_float("Введите t: ")

        try:
            f1 = F_block(a, b, 2, t)
            f2 = F_block(c, a, 3, t)
            f3 = F_block(b, a, 4, t)
            if f2 == 0:
                print("Ошибка: знаменатель F(c, a, 3) равен 0.")
            else:
                y = (f1 / f2) + f3
                print("F(a, b, 2) =", round(f1, 5))
                print("F(c, a, 3) =", round(f2, 5))
                print("F(b, a, 4) =", round(f3, 5))
                print("Итоговое значение y =", round(y, 5))
        except ValueError as err:
            print("Ошибка вычисления:", err)

    case "3":
        print("\nТаблица 1 — Вариант 2 (нажмите Enter для значений из таблицы или введите свои):")
        raw_a = input("Введите a (Enter для 8.23): ").strip().replace(",", ".")
        raw_b = input("Введите b (Enter для 3.05): ").strip().replace(",", ".")
        raw_c = input("Введите c (Enter для pi/3): ").strip().replace(",", ".")

        a = 8.23 if raw_a == "" else float(raw_a)
        b = 3.05 if raw_b == "" else float(raw_b)
        c = (math.pi / 3) if raw_c == "" else float(raw_c)

        try:
            z = calc_variant_2(a, b, c)
            print(f"Результат: Z = {z:.5f}")
            print("Контрольный ответ по таблице: Z = -14.20461")
        except ValueError as err:
            print("Ошибка вычисления:", err)

    case _:
        print("Неверный выбор пункта.")

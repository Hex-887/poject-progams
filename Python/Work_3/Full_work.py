import math

print("=== ПРАКТИЧЕСКАЯ РАБОТА №3: ОПЕРАТОР ЦИКЛА FOR ===")
print("1 — Задача 1: Сумма положительных и отрицательных до ввода 0")
print("2 — Задача 2: Таблица значений y = sin(x)")
print("3 — Вариант 2 (часть 1): Вычисление суммы F")
print("4 — Вариант 2 (часть 2): Вычисление произведения R")

# .strip() убирает случайные пробелы по краям при выборе пункта
choice = input("\nВведите номер задания (1-4): ").strip()

if choice == "1":
    sum_pos = 0.0
    sum_neg = 0.0
    
    for _ in range(100000):
        raw = input("Введите число (0 для выхода): ").strip().replace(",", ".")
        
        # Если случайно нажали пустой Enter — просто просим ввести снова
        if raw == "":
            print("Пустой ввод, введите число.")
            continue
            
        num = float(raw)
        if num == 0:
            break
        if num > 0:
            sum_pos += num
        else:
            sum_neg += num
            
    # round(..., 4) убирает хвосты вроде 3.3000000000000003 при сложении дробей
    print("Сумма положительных:", round(sum_pos, 4))
    print("Сумма отрицательных:", round(sum_neg, 4))

elif choice == "2":
    print("\n  x  |  y = sin(x)")
    print("------------------")
    for i in range(0, 11):
        x = i / 10
        y = math.sin(x)
        print(f"{x:4.1f} | {y:10.4f}")

elif choice == "3":
    F = 0.0
    print("\n  i  |  Текущая сумма F")
    print("-----------------------")
    for i in range(4, 21):
        F += math.sin(2 * i + 2) / math.cos(2 * i)
        print(f"{i:4d} | {F:15.3f}")
    print("\nИтоговое значение F =", round(F, 3))

elif choice == "4":
    # По умолчанию x = 10 (из таблицы), но можно нажать Enter для 10 или ввести своё число
    raw_x = input("Введите x (нажмите Enter для значения по умолчанию x = 10): ").strip().replace(",", ".")
    x = 10.0 if raw_x == "" else float(raw_x)
    
    # Защита от деления на ноль, если кто-то введет x, где tg(x) = 0 или ln(x*L) не определен
    if x <= 0:
        print("Ошибка: для вычисления ln(x * L) значение x должно быть больше 0.")
    else:
        prod = 1.0
        print("\n  L  |  Накопленное произведение")
        print("--------------------------------")
        for L in range(3, 16):
            term = (math.log(x * L) / 10000) + (1 / math.tan(x))
            prod *= term
            print(f"{L:4d} | {prod:25.6f}")
            
        R = 4 * (x ** 2) + prod
        print(f"\nИтоговое значение R (при x = {x:g}) =", round(R, 3))

else:
    print("Неверный номер задания.")

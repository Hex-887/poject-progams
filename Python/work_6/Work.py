import random

print("=== ПРАКТИЧЕСКАЯ РАБОТА №6 (СПИСКИ И МАССИВЫ: ВАРИАНТЫ 21 И 2) ===")
print("1 — Кортежи и списки (Вариант 21): проверка возрастания списка")
print("2 — Массивы, Задание 1 (Вариант 2): одномерный массив температур")
print("3 — Массивы, Задание 2 (Вариант 2): двумерный массив погрешностей")

choice = input("\nВведите номер задания (1-3): ").strip().lower()

match choice:
    case "1":
        # ПР №5 «Кортежи и списки» — Вариант 21
        mode = input("Нажмите Enter для списка из варианта 21 или введите 'свой' для ручного ввода: ").strip().lower()

        match mode:
            case "свой" | "svoy" | "да" | "yes" | "y":
                raw_items = input("Введите числа через пробел (поддерживаются +, -, точки и запятые): ").strip().split()
                k = []
                for item in raw_items:
                    clean = item.replace(",", ".")
                    k.append(float(clean) if "." in clean else int(clean))
            case _:
                k = [1, 2, 3, 4, 6, 5, 8, 9, 10]

        print("Список k:", k)

        if len(k) < 2:
            print("ДА")
        else:
            is_increasing = True
            for i in range(len(k) - 1):
                if k[i] >= k[i + 1]:
                    is_increasing = False
                    break

            print("ДА" if is_increasing else "НЕТ")

    case "2":
        # ПР №5 «Массивы в Python» — Вариант 2, Задание 1 (Одномерный массив)
        n = 20
        raw_t = input("Введите критическую температуру T_крит (Enter для 70.0 °C): ").strip().replace(",", ".")
        t_krit = 70.0 if raw_t == "" else float(raw_t)

        A = [round(random.uniform(-10.0, 95.0), 2) for _ in range(n)]

        print("\nИсходный массив температур (°C):")
        print(" ".join("%.2f" % x for x in A))

        max_val = max(A)
        min_val = min(A)
        avg_val = sum(A) / len(A)

        print("\n1) Максимальная температура: %.2f °C" % max_val)
        print("2) Минимальная температура: %.2f °C" % min_val)
        print("3) Средняя температура: %.2f °C" % avg_val)

        count_above = 0
        for temp in A:
            if temp > t_krit:
                count_above += 1
        print("4) Количество компонентов с температурой выше %.2f °C: %d" % (t_krit, count_above))

        if avg_val <= t_krit:
            print("5) Средняя температура в норме")
        else:
            print("5) Средняя температура больше нормы")

        A.sort(reverse=True)
        print("6) Отсортированный по убыванию массив:")
        print(" ".join("%.2f" % x for x in A))

    case "3":
        # ПР №5 «Массивы в Python» — Вариант 2, Задание 2 (Двумерный массив)
        raw_size = input("Введите размер матрицы (Enter для 8x8 по варианту или 9 для 9x9): ").strip()
        size = 8 if raw_size == "" else int(raw_size)

        A = [[round(random.uniform(0.05, 2.50), 2) for _ in range(size)] for _ in range(size)]

        print(f"\nИсходный двумерный массив A[{size}][{size}] (%):")
        for row in A:
            print("  ".join("%5.2f" % val for val in row))

        max_val = A[0][0]
        min_val = A[0][0]
        total_sum = 0.0
        total_count = size * size

        for row in A:
            for val in row:
                if val > max_val:
                    max_val = val
                if val < min_val:
                    min_val = val
                total_sum += val

        avg_val = total_sum / total_count

        print("\n1) Максимальная погрешность: %.2f%%" % max_val)
        print("2) Минимальная погрешность: %.2f%%" % min_val)
        print("3) Среднее арифметическое всех элементов: %.2f%%" % avg_val)

        D = []
        for row in A:
            for val in row:
                if val < 0.5:
                    D.append(val)

        print("4) Количество погрешностей меньше 0.5%%: %d" % len(D))
        print("   Одномерный массив D:", " ".join("%.2f" % x for x in D) if D else "пуст")

        D.sort(reverse=True)
        for row in A:
            row.sort(reverse=True)

        print("5) Массив D, упорядоченный по убыванию:")
        print("  ", " ".join("%.2f" % x for x in D) if D else "пуст")

    case _:
        print("Неверный номер задания.")

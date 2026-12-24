import random

print("=== ПРАКТИЧЕСКАЯ РАБОТА №5: МАССИВЫ В PYTHON (ВАРИАНТ 2) ===")
print("1 — Задание 1: Одномерный массив (Температура электронных компонентов)")
print("2 — Задание 2: Двумерный массив (Погрешности измерительных приборов)")

choice = input("\nВведите номер задания (1-2): ").strip().lower()

match choice:
    case "1":
        # --- БЛОК 1: Исходные данные и генерация массива ---
        n = 20
        raw_t = input("Введите критическую температуру T_крит (Enter для 70.0 °C): ").strip().replace(",", ".")
        t_krit = 70.0 if raw_t == "" else float(raw_t)

        # Генерируем 20 случайных температур в диапазоне от -10.0 до +95.0 °C
        A = [round(random.uniform(-10.0, 95.0), 2) for _ in range(n)]

        print("\nИсходный массив температур (°C):")
        print(" ".join("%.2f" % x for x in A))

        # --- БЛОК 2: Поиск максимума, минимума и среднего ---
        max_val = max(A)
        min_val = min(A)
        avg_val = sum(A) / len(A)

        print("\n1) Максимальная температура: %.2f °C" % max_val)
        print("2) Минимальная температура: %.2f °C" % min_val)
        print("3) Средняя температура: %.2f °C" % avg_val)

        # --- БЛОК 3: Подсчет элементов выше T_крит ---
        count_above = 0
        for temp in A:
            if temp > t_krit:
                count_above += 1
        print("4) Количество компонентов с температурой выше %.2f °C: %d" % (t_krit, count_above))

        # --- БЛОК 4: Анализ соответствия норме ---
        if avg_val <= t_krit:
            print("5) Средняя температура в норме")
        else:
            print("5) Средняя температура больше нормы")

        # --- БЛОК 5: Сортировка по убыванию (вариант 2 — чётный) ---
        A.sort(reverse=True)
        print("6) Отсортированный по убыванию массив:")
        print(" ".join("%.2f" % x for x in A))

    case "2":
        # --- БЛОК 1: Исходные данные и генерация двумерного массива ---
        raw_size = input("Введите размер матрицы (Enter для 8x8 по варианту или 9 для 9x9): ").strip()
        size = 8 if raw_size == "" else int(raw_size)

        # Генерируем двумерный массив погрешностей в диапазоне от 0.05% до 2.50%
        A = [[round(random.uniform(0.05, 2.50), 2) for _ in range(size)] for _ in range(size)]

        print(f"\nИсходный двумерный массив A[{size}][{size}] (%):")
        for row in A:
            print("  ".join("%5.2f" % val for val in row))

        # --- БЛОК 2: Поиск максимума, минимума и среднего ---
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

        # --- БЛОК 3: Отбор элементов меньше 0.5% в одномерный массив D ---
        D = []
        for row in A:
            for val in row:
                if val < 0.5:
                    D.append(val)

        print("4) Количество погрешностей меньше 0.5%%: %d" % len(D))
        print("   Одномерный массив D:", " ".join("%.2f" % x for x in D) if D else "пуст")

        # --- БЛОК 4: Сортировка по убыванию (вариант 2 — чётный) ---
        D.sort(reverse=True)
        for row in A:
            row.sort(reverse=True)

        print("5) Массив D, упорядоченный по убыванию:")
        print("  ", " ".join("%.2f" % x for x in D) if D else "пуст")

    case _:
        print("Неверный номер задания.")

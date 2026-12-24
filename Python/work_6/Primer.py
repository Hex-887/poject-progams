import random

print("=== ПРИМЕРЫ ИЗ МЕТОДИЧКИ: ПР №6 (КОРТЕЖИ И СПИСКИ) ===")
print("1 — Пример 1: Добавить введенный элемент в конец списка")
print("2 — Пример 2: Добавить элемент на указанную позицию")
print("3 — Пример 3: Объединить два случайных списка")
print("4 — Пример 4: Удалить элемент, введенный пользователем")
print("5 — Пример 5: Отсортировать случайный список по возрастанию")

choice = input("\nВведите номер примера (1-5): ").strip().lower()

match choice:
    case "1":
        spisok = random.sample(range(100), 7)
        print("Исходный список:", spisok)
        raw = input("Введите число (можно со знаком + или -): ").strip().replace(",", ".")
        chislo = float(raw) if "." in raw else int(raw)
        spisok.append(chislo)
        print("Список после добавления:", spisok)

    case "2":
        spisok = random.sample(range(100), 7)
        print("Исходный список:", spisok)
        raw = input("Введите число (можно со знаком + или -): ").strip().replace(",", ".")
        chislo = float(raw) if "." in raw else int(raw)
        poz = int(input("Введите позицию (индекс от 0): ").strip())
        spisok.insert(poz, chislo)
        print("Список после вставки:", spisok)

    case "3":
        spisok1 = random.sample(range(100), 7)
        spisok2 = random.sample(range(100), 5)
        print("Первый список:", spisok1)
        print("Второй список:", spisok2)
        spisok1.extend(spisok2)
        print("Объединенный список:", spisok1)

    case "4":
        spisok = [8, 9, -7, 7, 0]
        print("Исходный список:", spisok)
        raw = input("Введите число для удаления (можно со знаком + или -): ").strip().replace(",", ".")
        chislo = float(raw) if "." in raw else int(raw)
        if chislo in spisok:
            spisok.remove(chislo)
            print("Список после удаления:", spisok)
        else:
            print("Такого числа нет в списке.")

    case "5":
        spisok = random.sample(range(100), 7)
        print("Сгенерированный список:", spisok)
        spisok.sort(reverse=False)
        print("Отсортированный список:", spisok)

    case _:
        print("Неверный номер примера.")

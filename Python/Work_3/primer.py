print("=== ПРИМЕРЫ ИЗ МЕТОДИЧКИ: ОПЕРАТОР ЦИКЛА FOR ===")
print("1 — Пример 1: Вывод целых чисел от 0 до n-1")
print("2 — Пример 2: Сумма всех целых чисел меньше n (с промежуточным выводом)")
print("3 — Пример 3: Работа range() с началом, концом и шагом")
print("4 — Пример 4: Сумма n элементов ряда (1, -0.5, 0.25...)")

choice = input("\nВведите номер примера (1-4): ").strip()

if choice == "1":
    n = int(input("Введите целое число n: ").strip())
    for i in range(n):
        print(i)

elif choice == "2":
    n = int(input("Введите целое число n: ").strip())
    total = 0
    for i in range(n):
        print("Рассматриваем число", i)
        total += i
        print("Промежуточная сумма равна", total)
    print("Итоговая сумма всех этих чисел равна", total)

elif choice == "3":
    print("1) От 1 до 10:")
    for i in range(1, 11):
        print(i, end=" ")
    print("\n\n2) От 1 до 10 с шагом 2:")
    for i in range(1, 11, 2):
        print(i, end=" ")
    print("\n\n3) Обратный отсчет от 10 до 1:")
    for i in range(10, 0, -1):
        print(i, end=" ")
    print()

elif choice == "4":
    n = int(input("Введите количество элементов последовательности: ").strip())
    x = 1.0
    s = 0.0
    for i in range(n):
        print(round(x, 6))
        s += x
        x /= -2
    print("Сумма ряда:", round(s, 6))

else:
    print("Неверный номер примера.")

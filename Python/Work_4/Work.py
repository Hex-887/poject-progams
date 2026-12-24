import random

print("=== ПРАКТИЧЕСКАЯ РАБОТА №4: ОПЕРАТОР ЦИКЛА WHILE ===")
print("1 — Сумма положительных и отрицательных до ввода 0")
print("2 — Количество четных элементов до ввода 0")
print("3 — Сколько элементов равны наибольшему (до 0)")
print("4 — Натуральные числа в интервале (A, B)")
print("5 — Игра «Угадай число» (от 1 до 7)")
print("6 — Игра «Угадай число» (серия раундов, от 1 до 15, 3 попытки)")
print("7 — Квадраты натуральных чисел в интервале (A, B)")
print("8 — Все цифры числа N справа налево")
print("9 — Подбрасывание монеты 100 раз")

choice = input("\nВведите номер задачи (1-9): ")

if choice == "1":
    sum_pos = 0.0
    sum_neg = 0.0
    # Используем float и замену запятой на точку для дробных чисел
    num = float(input("Введите число (0 для выхода): ").replace(",", "."))
    while num != 0:
        if num > 0:
            sum_pos += num
        else:
            sum_neg += num
        num = float(input("Введите число (0 для выхода): ").replace(",", "."))
    # round(..., 4) убирает хвосты вроде 3.3000000000000003 при сложении дробей
    print("Сумма положительных:", round(sum_pos, 4))
    print("Сумма отрицательных:", round(sum_neg, 4))

elif choice == "2":
    even_count = 0
    num = int(input("Введите целое число (0 для выхода): "))
    while num != 0:
        if num % 2 == 0:
            even_count += 1
        num = int(input("Введите целое число (0 для выхода): "))
    print("Количество четных чисел:", even_count)

elif choice == "3":
    max_num = 0
    max_count = 0
    num = int(input("Введите натуральное число (0 для выхода): "))
    while num != 0:
        if num > max_num:
            max_num = num
            max_count = 1
        elif num == max_num:
            max_count += 1
        num = int(input("Введите натуральное число (0 для выхода): "))
    print("Наибольший элемент:", max_num)
    print("Количество равных ему элементов:", max_count)

elif choice == "4":
    a = int(input("Введите A: "))
    b = int(input("Введите B: "))
    current = a + 1
    while current < b:
        print(current)
        current += 1

elif choice == "5":
    secret = random.randint(1, 7)
    print("Угадай число от 1 до 7!")
    while True:
        guess = int(input("Ваш вариант: "))
        if guess == secret:
            print("Сердечно поздравляю с победой! Вы угадали!")
            break
        elif guess < secret:
            print("Больше!")
        else:
            print("Меньше!")

elif choice == "6":
    while True:
        secret = random.randint(1, 15)
        print("\n--- Новый раунд! Угадай число от 1 до 15 (есть 3 попытки) ---")
        attempts = 0
        while attempts < 3:
            guess = int(input("Ваш вариант: "))
            attempts += 1
            if guess == secret:
                print("Победа! Вы угадали!")
                break
            elif guess < secret:
                print("Больше!")
            else:
                print("Меньше!")
        else:
            print("GAME OVER. Было загадано число:", secret)

elif choice == "7":
    a = int(input("Введите A: "))
    b = int(input("Введите B: "))
    current = a + 1
    while current < b:
        print(current ** 2)
        current += 1

elif choice == "8":
    n = int(input("Введите целое число N > 0: "))
    while n > 0:
        print(n % 10)
        n //= 10

elif choice == "9":
    heads = 0
    tails = 0
    flips = 0
    while flips < 100:
        if random.randint(0, 1) == 0:
            heads += 1
        else:
            tails += 1
        flips += 1
    print("Орел выпал раз:", heads)
    print("Решка выпала раз:", tails)

else:
    print("Неверный номер задачи.")

import random

print("=== ПРИМЕРЫ ИЗ МЕТОДИЧКИ: ОПЕРАТОР ЦИКЛА WHILE ===")
print("1 — Пример 1: Квадраты чисел от 1 до 10")
print("2 — Пример 2: Количество цифр натурального числа n")
print("3 — Пример 3: Вычисление факториала числа")
print("4 — Пример 4: Ввод чисел до 0 с проверкой на отрицательное (while + else)")
print("5 — Пример 5: Игра «Угадай число» от 0 до 100 с выходом по exit")

choice = input("\nВведите номер примера (1-5): ").strip()

if choice == "1":
    i = 1
    while i <= 10:
        print(i ** 2)
        i += 1

elif choice == "2":
    n = int(input("Введите натуральное число n: ").strip())
    length = 0
    while n > 0:
        n //= 10
        length += 1
    print("Количество цифр:", length)

elif choice == "3":
    number = int(input("Введите число: ").strip())
    i = 1
    factorial = 1
    while i <= number:
        factorial *= i
        i += 1
    print("Факториал числа", number, "равен", factorial)

elif choice == "4":
    print("Вводите целые числа (0 для завершения):")
    a = int(input().strip())
    while a != 0:
        if a < 0:
            print("Встретилось отрицательное число:", a)
            break
        a = int(input().strip())
    else:
        print("Ни одного отрицательного числа не встретилось")

elif choice == "5":
    number = random.randint(0, 100)
    while True:
        answer = input("Угадай число от 0 до 100 (или exit для выхода): ").strip()
        if answer == "" or answer.lower() == "exit":
            print("Выход из программы")
            break
        if not answer.isdigit():
            print("Введи правильное целое число")
            continue
        guess = int(answer)
        if guess == number:
            print("Верно!")
            break
        elif guess > number:
            print("Загаданное число больше")
        else:
            print("Загаданное число меньше")

else:
    print("Неверный номер примера.")

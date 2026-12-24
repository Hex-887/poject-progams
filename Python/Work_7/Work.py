print("=== ПРИМЕРЫ ИЗ МЕТОДИЧКИ: СТРУКТУРЫ ДАННЫХ В PYTHON ===")
print("1 — Списки (Lists): создание, доступ, изменение, удаление, методы и перебор")
print("2 — Кортежи (Tuples): создание, распаковка, ключи словаря и методы")
print("3 — Словари (Dictionaries): создание, доступ get(), изменение, методы и перебор")
print("4 — Встроенные функции для коллекций (len, max, min, sum, sorted)")
print("5 — Практический пример: система учета студентов")

choice = input("\nВведите номер примера (1-5): ").strip().lower()

match choice:
    case "1":
        # 1. Списки (Lists)
        fruits = ['яблоко', 'банан', 'апельсин', 'груша', 'киви']
        print("Первый элемент:", fruits[0], "| Последний:", fruits[-1])
        print("Срез [1:3]:", fruits[1:3])

        fruits[1] = 'манго'
        fruits.append('виноград')
        fruits.insert(1, 'персик')
        fruits.extend(['лимон', 'лайм'])
        print("После изменений:", fruits)

        removed = fruits.pop()
        print(f"Удален последний ({removed}), осталось:", fruits)

        numbers = [5, 2, 8, 2, 1, 5, 9, 2]
        print("Количество двоек:", numbers.count(2))
        print("Индекс восьмерки:", numbers.index(8))
        numbers_copy = numbers.copy()
        numbers.sort()
        print("Отсортированный:", numbers)
        print("Копия исходного:", numbers_copy)

        print("Перебор через enumerate:")
        for index, fruit in enumerate(['яблоко', 'банан', 'апельсин']):
            print(f"  Фрукт #{index}: {fruit}")

    case "2":
        # 2. Кортежи (Tuples)
        single_element = (42,)
        point = (3, 7)
        x, y = point
        print(f"Кортеж из 1 элемента: {single_element}, распаковка точки: x = {x}, y = {y}")

        locations = {(0, 0): "Начало", (5, 3): "Сокровище"}
        print("Словарь с ключами-кортежами:", locations[(5, 3)])

        colors = ('красный', 'зеленый', 'синий', 'зеленый')
        print("Количество 'зеленый':", colors.count('зеленый'))
        print("Индекс 'синий':", colors.index('синий'))

    case "3":
        # 3. Словари (Dictionaries)
        student = {'имя': 'Иван', 'возраст': 20, 'курс': 1}
        print("Имя:", student['имя'])
        print("Безопасный доступ get('группа'):", student.get('группа', 'Не указана'))

        student['возраст'] = 21
        student['группа'] = 'ПИ-101'
        removed_course = student.pop('курс')
        print(f"Удален курс: {removed_course}. Словарь сейчас:", student)

        book = {'название': 'Мастер и Маргарита', 'автор': 'Булгаков', 'год': 1967}
        print("Ключи:", list(book.keys()))
        print("Значения:", list(book.values()))
        print("Есть ли ключ 'автор':", 'автор' in book)
        book.update({'год': 1966, 'жанр': 'роман'})
        print("После update:", book)

        print("Перебор пар ключ-значение:")
        for key, value in student.items():
            print(f"  {key}: {value}")

    case "4":
        # 4. Встроенные функции для работы с коллекциями
        numbers = [5, 2, 8, 1, 9, 3]
        print("Список:", numbers)
        print("Длина:", len(numbers))
        print("Максимум:", max(numbers))
        print("Минимум:", min(numbers))
        print("Сумма:", sum(numbers))
        print("Новый отсортированный список:", sorted(numbers))

        grades = {'математика': 5, 'физика': 4, 'информатика': 5}
        print("Отсортированные ключи словаря:", sorted(grades))

    case "5":
        # 5. Практический пример: система учета студентов
        students = [
            {'id': 1, 'имя': 'Иван', 'оценки': [4, 5, 4, 3]},
            {'id': 2, 'имя': 'Мария', 'оценки': [5, 5, 4, 5]},
            {'id': 3, 'имя': 'Алексей', 'оценки': [4, 4, 5, 4]}
        ]
        students.append({'id': 4, 'имя': 'Ольга', 'оценки': [5, 4, 5, 5]})

        print("Список студентов:")
        for student in students:
            avg = sum(student['оценки']) / len(student['оценки'])
            print(f"  Студент: {student['имя']}, Средний балл: {avg:.2f}")

        # Поиск студента (сделаем нечувствительным к регистру и пробелам!)
        search_name = input("\nВведите имя студента для поиска (Enter для 'Мария'): ").strip().lower()
        if search_name == "":
            search_name = "мария"

        for student in students:
            if student['имя'].lower() == search_name:
                print("Найден студент:", student)
                break
        else:
            print("Студент с таким именем не найден.")

        students_dict = {student['id']: student for student in students}
        print("Студент с ID 2:", students_dict[2])

        subjects = ('математика', 'физика', 'информатика', 'история')
        grades_by_subject = {}
        for i, subject in enumerate(subjects):
            grades_by_subject[subject] = [student['оценки'][i] for student in students]
        print("Оценки по математике:", grades_by_subject['математика'])

    case _:
        print("Неверный номер примера.")

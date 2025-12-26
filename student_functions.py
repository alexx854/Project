# Загрузка данных журнала из файла
f = open("table_of_students.txt")
table = [x.split() for x in f]


def top_students():
    # Заголовок топ-5 по посещаемости
    print("\n" + "=" * 75)
    print("Топ-5 учеников с наибольшей посещаемостью")
    print("   Фамилия".ljust(15) + " Имя".ljust(10) + "Ср. оценка".ljust(14) + "Пропусков".ljust(
        14) + "Посещаемость".ljust(15))
    print("-" * 75)

    students = []  # Список: (индекс, рейтинг, ср.оценка, пропуски, % посещаемости)

    # Подсчет статистики для каждого ученика
    for i in range(1, len(table)):
        summ_of_grades = 0
        count_of_grades = 0
        count_of_attendance = 0
        count_of_non_attendance = 0

        # Анализ всех дат для i-го ученика
        for j in range(2, len(table[i])):
            if table[i][j] == "+":
                count_of_attendance += 1
                continue
            if table[i][j] == "-":
                count_of_non_attendance += 1
                continue
            if table[i][j] in "12345":
                count_of_attendance += 1
                count_of_grades += 1
                summ_of_grades += int(table[i][j])

        # Средняя оценка (0 если оценок нет)
        if count_of_grades != 0:
            average_grade = round(summ_of_grades / count_of_grades, 2)
        else:
            average_grade = 0

        # Процент посещаемости
        percent_of_attendance = round((count_of_attendance / (count_of_attendance + count_of_non_attendance) * 100),
                                      2) if (count_of_attendance + count_of_non_attendance) > 0 else 0

        # Формула рейтинга: 70% оценка + 30% посещаемость
        score = average_grade * 0.7 + (percent_of_attendance / 100) * 30
        students.append((i, score, average_grade, count_of_non_attendance, percent_of_attendance))

    # Сортировка по рейтингу (лучшие сверху)
    students.sort(key=lambda x: x[1], reverse=True)

    # Вывод топ-5 учеников
    for place in range(5):
        i, score, avg, misses, att = students[place]
        surname = table[i][0].ljust(11)
        name = table[i][1].ljust(14)
        avg_str = f"{avg:.2f}".ljust(14)
        misses_str = str(misses).ljust(14)
        att_str = f"{att:.1f} %".ljust(15)
        print(f"{place + 1}. {surname}{name}{avg_str}{misses_str}{att_str}")

    print("=" * 75)


def worst_students():
    # Заголовок анти-топа по посещаемости
    print("\n" + "=" * 75)
    print("Топ-5 учеников с наименьшей посещаемостью")
    print("   Фамилия".ljust(15) + "Имя".ljust(10) + "Ср. оценка".ljust(14) + "Пропусков".ljust(
        14) + "Посещаемость".ljust(15))
    print("-" * 75)

    students = []  # Список: (индекс, рейтинг, ср.оценка, пропуски, %посещаемости)

    # Цикл по всем ученикам (пропускаем строку 0 с заголовками дат)
    for i in range(1, len(table)):
        # Инициализация счетчиков статистики для текущего ученика
        summ_of_grades = 0  # Сумма всех оценок
        count_of_grades = 0  # Количество оценок
        count_of_attendance = 0  # Количество присутствий
        count_of_non_attendance = 0  # Количество пропусков

        # Анализ всех дат (столбцов) для i-го ученика
        for j in range(2, len(table[i])):
            if table[i][j] == "+":  # Присутствие без оценки
                count_of_attendance += 1
                continue
            if table[i][j] == "-":  # Пропуск занятия
                count_of_non_attendance += 1
                continue
            if table[i][j] in "12345":  # Оценка (присутствие + балл)
                count_of_attendance += 1
                count_of_grades += 1
                summ_of_grades += int(table[i][j])

        # Средняя оценка (0 если нет оценок)
        if count_of_grades != 0:
            average_grade = round(summ_of_grades / count_of_grades, 2)
        else:
            average_grade = 0

        # Процент посещаемости (присутствие / все отметки)
        percent_of_attendance = round((count_of_attendance / (count_of_attendance + count_of_non_attendance) * 100),
                                      2) if (count_of_attendance + count_of_non_attendance) > 0 else 0

        # Комплексный рейтинг: 70% оценка + 30% посещаемость
        score = average_grade * 0.7 + (percent_of_attendance / 100) * 30
        students.append((i, score, average_grade, count_of_non_attendance, percent_of_attendance))

    # Сортируем по рейтингу (худшие сверху)
    students.sort(key=lambda x: x[1])

    # Вывод худших 5 учеников
    for place in range(5):
        i, score, avg, misses, att = students[place]
        surname = table[i][0].ljust(11)
        name = table[i][1].ljust(14)
        avg_str = f"{avg:.2f}".ljust(14)
        misses_str = str(misses).ljust(14)
        att_str = f"{att:.1f} %".ljust(15)
        print(f"{place + 1}. {surname}{name}{avg_str}{misses_str}{att_str}")

    print("=" * 75)


def top_avg_students():
    # Заголовок топ-5 по средним оценкам
    print("\n" + "=" * 75)
    print("Топ-5 лучших по оценке")
    print("   Фамилия".ljust(15) + "Имя".ljust(10) + "Ср. оценка".ljust(14) + "Пропусков".ljust(
        14) + "Посещаемость".ljust(15))
    print("-" * 75)

    students = []  # Список: (индекс, ср.оценка, пропуски, %посещаемости)

    # Цикл по всем ученикам (пропускаем строку 0 с заголовками дат)
    for i in range(1, len(table)):
        # Инициализация счетчиков статистики для текущего ученика
        summ_of_grades = 0  # Сумма всех оценок
        count_of_grades = 0  # Количество оценок
        count_of_attendance = 0  # Количество присутствий
        count_of_non_attendance = 0  # Количество пропусков

        # Анализ всех дат (столбцов) для i-го ученика
        for j in range(2, len(table[i])):
            if table[i][j] == "+":  # Присутствие без оценки
                count_of_attendance += 1
                continue
            if table[i][j] == "-":  # Пропуск занятия
                count_of_non_attendance += 1
                continue
            if table[i][j] in "12345":  # Оценка (присутствие + балл)
                count_of_attendance += 1
                count_of_grades += 1
                summ_of_grades += int(table[i][j])

        # Средняя оценка (0 если нет оценок)
        if count_of_grades != 0:
            average_grade = round(summ_of_grades / count_of_grades, 2)
        else:
            average_grade = 0

        # Процент посещаемости (присутствие / все отметки)
        percent_of_attendance = round((count_of_attendance / (count_of_attendance + count_of_non_attendance) * 100),
                                      2) if (count_of_attendance + count_of_non_attendance) > 0 else 0

        # Сохранение данных (ТОЛЬКО оценка важна для сортировки)
        students.append((i, average_grade, count_of_non_attendance, percent_of_attendance))

    # Сортируем ТОЛЬКО по средней оценке (лучшие сверху)
    students.sort(key=lambda x: x[1], reverse=True)

    # Вывод топ-5 по оценкам
    for place in range(5):
        i, avg, misses, att = students[place]
        surname = table[i][0].ljust(11)
        name = table[i][1].ljust(14)
        avg_str = f"{avg:.2f}".ljust(14)
        misses_str = str(misses).ljust(14)
        att_str = f"{att:.1f} %".ljust(15)
        print(f"{place + 1}. {surname}{name}{avg_str}{misses_str}{att_str}")

    print("=" * 75)


def worst_avg_students():
    # Заголовок анти-топа по средним оценкам
    print("\n" + "=" * 75)
    print("Топ-5 худших по оценке")
    print("   Фамилия".ljust(15) + "Имя".ljust(10) + "Ср. оценка".ljust(14) + "Пропусков".ljust(
        14) + "Посещаемость".ljust(15))
    print("-" * 75)

    students = []  # Список: (индекс, ср.оценка, пропуски, %посещаемости)

    # Цикл по всем ученикам (пропускаем строку 0 с заголовками дат)
    for i in range(1, len(table)):
        # Инициализация счетчиков статистики для текущего ученика
        summ_of_grades = 0  # Сумма всех оценок
        count_of_grades = 0  # Количество оценок
        count_of_attendance = 0  # Количество присутствий
        count_of_non_attendance = 0  # Количество пропусков

        # Анализ всех дат (столбцов) для i-го ученика
        for j in range(2, len(table[i])):
            if table[i][j] == "+":  # Присутствие без оценки
                count_of_attendance += 1
                continue
            if table[i][j] == "-":  # Пропуск занятия
                count_of_non_attendance += 1
                continue
            if table[i][j] in "12345":  # Оценка (присутствие + балл)
                count_of_attendance += 1
                count_of_grades += 1
                summ_of_grades += int(table[i][j])

        # Средняя оценка (0 если нет оценок)
        if count_of_grades != 0:
            average_grade = round(summ_of_grades / count_of_grades, 2)
        else:
            average_grade = 0

        # Процент посещаемости (присутствие / все отметки)
        percent_of_attendance = round((count_of_attendance / (count_of_attendance + count_of_non_attendance) * 100),
                                      2) if (count_of_attendance + count_of_non_attendance) > 0 else 0

        # Сохранение данных (оценка для сортировки)
        students.append((i, average_grade, count_of_non_attendance, percent_of_attendance))

    # Сортируем ТОЛЬКО по средней оценке (худшие сверху)
    students.sort(key=lambda x: x[1])

    # Вывод худших 5 по оценкам
    for place in range(5):
        i, avg, misses, att = students[place]
        surname = table[i][0].ljust(11)
        name = table[i][1].ljust(14)
        avg_str = f"{avg:.2f}".ljust(14)
        misses_str = str(misses).ljust(14)
        att_str = f"{att:.1f} %".ljust(15)
        print(f"{place + 1}. {surname}{name}{avg_str}{misses_str}{att_str}")

    print("=" * 75)

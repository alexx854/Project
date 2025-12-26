from graf_functions import *
# Открываем файл с данными журнала для чтения
f = open("table_of_students.txt")
# Разбиваем каждую строку на список слов (Фамилия имя + посещаемость)
table = [x.split() for x in f]


def menu():
    # Выводит главное меню с 8 пунктами аналитики
    print("""(1) Успех ученика
(2) Общие успехи
(3) Топ-5 учеников с наибольшей посещаемостью
(4) Топ-5 учеников с наименьшей посещаемостью
(5) Топ-5 лучших по оценке
(6) Топ-5 худших по оценке
(7) Самые посещаемые занятия
(8) Самые непосещаемые занятия
(9) График посещений за все время""")


def student_result():
    # Выводит список учеников для выбора (номер + фамилия имя)
    print("Выберите ученика: ")
    for i in range(1, len(table)):
        print(f"({i}) {table[i][0]} {table[i][1]}")

    # Цикл ввода с проверкой: должно быть число в правильном диапазоне
    while True:
        try:
            student_id = int(input())
            if 1 <= student_id < len(table):
                break
            print("Неверный номер ученика")
        except:
            print("Введите число")

    # Красивая таблица для вывода
    print("\n" + "=" * 75)
    print("Фамилия".ljust(15) + "Имя".ljust(10) + "Ср. оценка".ljust(14) + "Пропусков".ljust(14) + "Посещаемость".ljust(15))
    print("-" * 75)

    # Создаем счетчики для оценок и посещаемости
    summ_of_grades = 0
    count_of_grades = 0
    count_of_attendance = 0
    count_of_non_attendance = 0

    # Анализ всех дат для выбранного ученика
    for j in range(2, len(table[0])):
        if table[student_id][j] == "+":
            count_of_attendance += 1
            continue
        if table[student_id][j] == "-":
            count_of_non_attendance += 1
            continue
        if table[student_id][j] in "12345":
            count_of_attendance += 1
            count_of_grades += 1
            summ_of_grades += int(table[student_id][j])

    # Вычисление средней оценки (или "Оценок нет")
    if count_of_grades != 0:
        average_grade = round(summ_of_grades / count_of_grades, 2)
    else:
        average_grade = "Оценок нет"

    # Процент посещаемости (учитывает только + и -)
    percent_of_attendance = round((count_of_attendance / (count_of_attendance + count_of_non_attendance) * 100), 2) if (count_of_attendance + count_of_non_attendance) > 0 else 0

    # Форматирование данных для вывода в таблицу
    surname = table[student_id][0].ljust(15)
    name = table[student_id][1].ljust(10)
    avg = str(average_grade).ljust(14)
    misses = str(count_of_non_attendance).ljust(14)
    attendance = (str(percent_of_attendance) + " %").ljust(15)

    # Вывод строки статистики выбранного ученика
    print(f"{surname}{name}{avg}{misses}{attendance}")
    print("=" * 75)

    # Детальная таблица: все даты и отметки ученика
    print("\nДетали по датам:")
    for i in range(len(table[0])):
        print(f"{table[0][i]} : {table[student_id][i]}")

    graph_one_student_grades(student_id)

def general_result():
    # Заголовок таблицы со статистикой всех учеников класса
    print("\n" + "=" * 75)
    print("Фамилия".ljust(15) + "Имя".ljust(10) + "Ср. оценка".ljust(14) + "Пропусков".ljust(14) + "Посещаемость".ljust(
        15))
    print("-" * 75)

    # Цикл по всем ученикам
    for i in range(1, len(table)):
        # Счетчики статистики для текущего ученика
        summ_of_grades = 0
        count_of_grades = 0
        count_of_attendance = 0
        count_of_non_attendance = 0

        # Анализ всех дат для выбранного ученика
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

        # Средняя оценка или "Оценок нет"
        if count_of_grades != 0:
            average_grade = round(summ_of_grades / count_of_grades, 2)
        else:
            average_grade = "Оценок нет"

        # Процент посещаемости
        percent_of_attendance = round((count_of_attendance / (count_of_attendance + count_of_non_attendance) * 100), 2)

        # Форматирование строки ученика для таблицы
        surname = table[i][0].ljust(15)
        name = table[i][1].ljust(13)
        avg = str(average_grade).ljust(14)
        misses = str(count_of_non_attendance).ljust(14)
        attendance = (str(percent_of_attendance) + " %").ljust(15)

        # Вывод строки статистики ученика
        print(f"{surname}{name}{avg}{misses}{attendance}")

    print("=" * 75)
    graph_grades()

def top_dates_attendance():
    # Заголовок таблицы
    print("\n" + "=" * 75)
    print("Самые посещаемые занятия")
    print("   Дата".ljust(15) + "Посетило".ljust(10) + "Пропустило".ljust(12) + "Посещаемость".ljust(15))
    print("-" * 75)

    dates_stats = []  # Список кортежей: (индекс колонки, дата, посетило, пропустило, %)

    # Проходим по всем датам
    for col in range(2, len(table[0])):
        date = table[0][col]
        attended = 0  # Счетчик присутствующих (+ или оценки)
        missed = 0  # Счетчик пропусков (-)

        # Считаем статистику по всем ученикам для этой даты
        for row in range(1, len(table)):
            mark = table[row][col]
            if mark == "+":
                attended += 1
            elif mark in "12345":  # Оценки тоже = присутствие
                attended += 1
            elif mark == "-":
                missed += 1

        total = attended + missed  # Общее количество отметок
        attendance_percent = round((attended / total * 100), 1) if total > 0 else 0

        # Сохраняем статистику даты
        dates_stats.append((col, date, attended, missed, attendance_percent))

    # Сортируем по посещаемости (лучшие даты сверху)
    dates_stats.sort(key=lambda x: x[4], reverse=True)

    # Выводим топ-5
    for place in range(min(5, len(dates_stats))):
        col, date, attended, missed, att = dates_stats[place]
        date_str = date.ljust(15)
        att_str = str(attended).ljust(10)
        miss_str = str(missed).ljust(12)
        perc_str = f"{att:.1f} %".ljust(15)
        print(f"{place + 1}. {date_str}{att_str}{miss_str}{perc_str}")

    print("=" * 75)


def worst_dates_attendance():
    # Заголовок таблицы
    print("\n" + "=" * 75)
    print("Самые непосещаемые занятия")
    print("   Дата".ljust(15) + "Посетило".ljust(10) + "Пропустило".ljust(12) + "Посещаемость".ljust(15))
    print("-" * 75)

    dates_stats = []  # Список: (индекс колонки, дата, посетило, пропустило, %)

    # Анализ всех дат
    for col in range(2, len(table[0])):
        date = table[0][col]
        attended = 0  # Присутствующие (+ или оценки)
        missed = 0  # Пропуски (-)

        # Подсчет по всем ученикам для текущей даты
        for row in range(1, len(table)):
            mark = table[row][col]
            if mark == "+":
                attended += 1
            elif mark in "12345":  # Оценки = присутствие
                attended += 1
            elif mark == "-":
                missed += 1

        total = attended + missed
        attendance_percent = round((attended / total * 100), 1) if total > 0 else 0

        dates_stats.append((col, date, attended, missed, attendance_percent))

    # Сортировка по посещаемости (худшие сверху)
    dates_stats.sort(key=lambda x: x[4])

    # Вывод топ-5 худших дат
    for place in range(min(5, len(dates_stats))):
        col, date, attended, missed, att = dates_stats[place]
        date_str = date.ljust(15)
        att_str = str(attended).ljust(10)
        miss_str = str(missed).ljust(12)
        perc_str = f"{att:.1f} %".ljust(15)
        print(f"{place + 1}. {date_str}{att_str}{miss_str}{perc_str}")

    print("=" * 75)



import matplotlib.pyplot as plt  # Библиотека для построения графиков

# Загрузка данных журнала из файла
f = open("table_of_students.txt")
table = [x.split() for x in f]


def graph_attitudes():
    attendances_per_day = []  # Количество посещений по дням
    days = []  # Список дат для оси X

    # Подсчет посещений по каждому дню (столбцу)
    for col in range(2, len(table[0])):
        count_of_attendance = 0
        for row in range(2, len(table)):
            if table[row][col] in "12345+":
                count_of_attendance += 1
        attendances_per_day += [count_of_attendance]

    # Сбор всех дат для графика
    for col in range(2, len(table[0])):
        days += [table[0][col]]

    # Линейный график динамики посещаемости
    plt.plot(days, attendances_per_day)
    plt.xlabel("Дата")  # Подпись оси X
    plt.ylabel('Количество посещений')  # Подпись оси Y
    plt.title('Посещения за день')  # Заголовок графика
    plt.show()


def graph_grades():
    grades = [0, 0, 0, 0, 0]  # Счетчики оценок 1,2,3,4,5

    # Подсчет всех оценок по классу
    for row in range(1, len(table)):
        for col in range(2, len(table[0])):
            if table[row][col] not in "+-":
                grades[int(table[row][col]) - 1] += 1

    labels = ["1", "2", "3", "4", "5"]
    plt.pie(grades, labels=labels, autopct='%1.1f%%')  # Круговая диаграмма
    plt.title("Распределение оценок по классу")
    plt.show()


def graph_one_student_grades(student_id):
    grades = [0, 0, 0, 0, 0]  # Счетчики оценок для одного ученика
    row = student_id  # Индекс строки ученика

    # Подсчет оценок конкретного ученика по всем датам
    for col in range(2, len(table[0])):
        if table[row][col] not in "+-":
            grades[int(table[row][col]) - 1] += 1

    labels = ["1", "2", "3", "4", "5"]
    plt.pie(grades, labels=labels, autopct='%1.1f%%')
    plt.title("Оценки ученика")
    plt.show()

# Импорт всех функций из модулей журнала успеваемости
from functions import *
from student_functions import *
from graf_functions import *


# Основной цикл программы
while True:
    menu()  # Показать меню выбора функции
    user_input = input()  # Получить выбор пользователя

    # Обработка выбора пунктов меню
    if user_input == "1":
        student_result()  # Детальная статистика одного ученика
    elif user_input == "2":
        general_result()  # Статистика всего класса
    elif user_input == "3":
        top_students()  # Топ-5 по посещаемости
    elif user_input == "4":
        worst_students()  # Анти-топ по посещаемости
    elif user_input == "5":
        top_avg_students()  # Топ-5 по оценкам
    elif user_input == "6":
        worst_avg_students()  # Худшие по оценкам
    elif user_input == "7":
        top_dates_attendance()  # Лучшие занятия по посещаемости
    elif user_input == "8":
        worst_dates_attendance()  # Худшие занятия по посещаемости
    elif user_input == "9":
        graph_attitudes()  # Графики
    else:
        print("Неверный ввод")
        continue

    # Запрос на продолжение/выход после выполнения функции
    exit_input = input("""Нажмите (0) для завершения. Для продолжения нажмите любую клавишу: """)
    if exit_input == "0":
        print("Всего доброго!")
        exit()  # Завершение программы


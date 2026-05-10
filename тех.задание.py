from random import randint
from datetime import datetime
talons = []
while True:
    print("1. Выдача талона")
    print("2. Сдача талона")
    user_input = input("Выберите действие: ")

    if user_input == "1":
        user_num = input("Введите номер машины: ")
        print("Талон выдан: ")

        talon_num = randint(100000, 999999)
        print(f"Номер талона: {talon_num}")
        print(f"Номер машины: {user_num}")

        time = datetime.now()
        print(f"Время выдачи: {time}")

    elif user_input == "2":
         print("Введите номер талона: ")


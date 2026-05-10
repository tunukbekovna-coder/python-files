# from random import randint
#
# from lesson1 import user_num
#
# num = randint(1,100)
# while True:
#     user_num = int(input())
#
# from random import choice
# import random
#
# comp_choice = ["камень","ножницы","бумага"]
# print(choice(comp_choice))

# import datetime
#
# date = datetime.date.today()
# time = datetime.time()
#
# print(time)
# print(date)

# import time
#
# print("Взлом Пентагона...")
# print(5)
# time.sleep(1)
# print(4)
# time.sleep(1)
# print(3)
# time.sleep(1)
# print(2)
# time.sleep(1)
# print(1)
# time.sleep(1)
# print("__________________")
# time.sleep(1)
# print("Доступ разрешен! Пентагон взломан")


import random

comp_choice = ["камень","ножницы","бумага"]
player = input("Выберите предмет: ")
computer = random.choice(comp_choice)

while True:
    if player == computer:
        print("Ничья! выборы одинаковые")
    elif player == "камень" and "бумага":
        print("Вы проиграли Ваш выбор: камень Выбор компьютера: бумага")
    elif player == "бумага" and "камень":
        print("Вы выиграли Ваш выбор: бумага Выбор компьютера: камень ")
    elif player == "камень" and "ножницы":
        print("Вы выиграли  Ваш выбор: камень Выбор компьютера: ножницы")
    elif player == "ножницы" and "камень":
        print("Вы проиграли  Ваш выбор: ножницы Выбор компьютера: камень")
    elif player == "бумага" and "ножницы":
        print("Вы проиграли  Ваш выбор: бумага Выбор компьютера: ножницы")
    elif player == "ножницы" and "бумага":
        print("Вы выирали  Ваш выбор: ножницы Выбор компьютера: бумага")
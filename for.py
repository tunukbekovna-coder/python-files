# fruits = ["apple","banana","watermelon"]
# for fruit in fruits:
#     print(fruit)
#
# age = '17'
# for i in age:
#     print(i)
# #
# animals = "cat","dog"
# for animal in animals:
#     print(animal)


# numbers = [1,2,4]
# for number in numbers:
#     print("Да цикл работает")

# playlist = ["cocomelon","want u","dancing"]
# for play in playlist:
#     print(f"Сейчас играет {play}")
#
# while True:
#  print(playlist[0])
#  print(playlist[1])
#  print(playlist[2])
#  break

# numbers = [1,2,3,4,5,6,7,8,9,10]
# for number in numbers:
#     print(number)

# grades = [66,22,55,99,100,33,77]
# group_a = []
# group_b = []
# print(grades)
# for grade in grades:
#     if grade >= 60:
#         print(f"У вас {grade} баллов,вы попали в первую группу!")
#         group_a.append(grade)
#
#     else:
#         print(f"У вас {grade} баллов,вы попали во вторую группу!")
#         group_b.append(grade)
# print(grades)
# group_a.sort()

# user_name = input('Введите ваше имя: ')
# user_result = input('Введите ваш результат экзамена: ')
# if grade >= 50:
#     print(f"Вы не прошли экзамен!")
# elif grade <= 50:
#     print(f"Вы прошли экзамен!")


tasks = []
while True:
    task = input("Введите свои задачи: ")
    tasks.append(task)
    if task == "Стоп":
        tasks.remove('Стоп')

        for i in tasks:
            print(f"Список ваших задач {i}")
        break

# name = "Max"
# if "Max" in name:
#     if "M" in name:
#         print(False)
#     print(True)
#
#     while True:
#         for i in range(10):
#             print(i)
# fruits = ['apple','banana','grape']
# for fruit in fruits:
#     for f in fruit:
#         print(f)
#     print(fruit)



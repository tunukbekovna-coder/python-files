# file = open('notes.txt','a')
# file.write("\n Это третий текст")
# file.close()
#
# file = open('notes.txt','r')
# content = file.read()
# print(content)
# file.close


#
# with open("text.txt", "w", encoding='utf-8') as f:
#     f.write('Фатима')
#     f.write('арууке')
#     f.write(' Давид')
#     print("Файл сохранен")

# import json
#
# player_score = {"name": "Ghoul", "level": 10}
#
# with open("save.json", 'w', encoding='utf-8') as p:
#     json.dump(player_score, p)
#
#     with open("save.json", 'r') as p:
#         content = json.load(p)
#         print(content)
#
#     print("Дамп прошел успешно!")

# word = input("Что ищете?: ")
#
# with open("google.txt", 'r', encoding='utf-8') as g:
#     for line in g:
#         if word.lower() in line.lower():
#             print("Найдено", line)

# tasks = []
# while True:
#     print("Добро пожаловать в заметки!\n ")
#     print()
#     print("1 - добавить задачу")
#     print("2 - удалить задачу")
#     print("3 - посмотреть все задачи")
#     print("4 - сохранить все задачи")
#     print("5 - выход из заметки")
#     user_input = input("Введите ваш выбор: ")
#
#     if user_input == "1":
#         user_tasks = input("Введи задачу: ")
#         tasks.append(user_tasks)
#     elif user_input == "2":
#         for task in enumerate(tasks, start=0+1):
#             print(f"Твои задачи {task}")
#         user_task_remove = input("Что удалить: ")
#         tasks.remove(user_task_remove)
#         print(user_task_remove, "Удален ")
#     elif user_input == "3":
#         print("Список твоих задач")
#         for i in tasks:
#             print(i)
#     elif user_input == "4":
#         with open("notess.txt", 'a', encoding='utf-8') as f:
#             for t in tasks:
#                 f.write(t+"\n")
#     elif user_input == "5":
#         print("Выход из программы . . .")
#         break
#
try:

    a = int(input("Введите первое число:"))
    b = int(input("Введите второе число:"))
    operation = input("Введите операцию(+ - * //:")

    if operation == "+":
        print(a + b)

    elif operation == "-":
        print(a - b)

    elif operation == "*":
        print(a * b)

    elif operation == "//":
        print(a // b)

except ValueError:
    print("Вводите только числа!")
except ZeroDivisionError:
    print("Числа не делятся на 0")



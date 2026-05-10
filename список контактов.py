tasks = []
while True:
    print("Добро пожаловать в заметки!\n ")
    print()
    print("1 - добавить задачу")
    print("2 - удалить задачу")
    print("3 - посмотреть все задачи")
    print("4 - сохранить все задачи")
    print("5 - выход из заметки")
    user_input = input("Введите ваш выбор: ")

    if user_input == "1":
        user_tasks = input("Введи задачу: ")
        tasks.append(user_tasks)
    elif user_input == "2":
        for task in enumerate(tasks, start=0+1):
            print(f"Твои задачи {task}")
        user_task_remove = input("Что удалить: ")
        tasks.remove(user_task_remove)
        print(user_task_remove, "Удален ")
    elif user_input == "3":
        print("Список твоих задач")
        for i in tasks:
            print(i)
    elif user_input == "4":
        with open("notess.txt", 'a', encoding='utf-8') as f:
            for t in tasks:
                f.write(t+"\n")
    elif user_input == "5":
        print("Выход из программы . . .")
        break

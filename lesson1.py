# # print("Hello world!")
# # print("Saltanat")
# name = "Salta"
# age = 13
#
# print(type(name))
# print(type(age))
#
# user_name = input("Как вас зовут?:")
# print(user_name)
# name = input("как вас зовут?:")
# print(name)
# print(type(name))
#
# age = input("Введите ваш возраст:")
# print(age)
# print(type(age))
#
# user_num = int(input("Введите первое число:"))
# user_num_1 = int(input("Введите второе число:"))
# print(user_num + user_num_1)
#
# name = "Max"
# age = 18
#
# print(name * age)
# print(name + age)
# print(name - age)
# print(name // age)
#
#
# user_num = int(input("Введите первое число:"))
# user_num_1 = int(input("Введите второе число:"))
# operation = input("Введите операцию(+ - * //:")
#
# if operation == "+":
#       print(user_num + user_num_1)
#
# elif operation == "-":
#      print(user_num - user_num_1)
#
# elif operation == "*":
#     print(user_num * user_num_1)
#
# elif operation == "//":
#     print(user_num // user_num_1)
# else:
#     print("Вводи правильность кода")
#
#
# num = 99
# num_2 = 66
#
# print(num > num_2)
# print(num < num_2)
# print(num == num_2)
# print(num != num_2)
# print(num <= num_2)
# print(num >= num_2)
#
# num = 200
# num_3 = 100
#
# print(num > num_3)
# print(num < num_3)
# print(num == num_3)
# print(num != num_3)
# print(num <= num_3)
# print(num >= num_3)
#
#
# citizenship = input("Какое у вас гражданство:")
# age = int(input("Сколько вам лет: "))
#
# if citizenship == "Кыргыз" and age >= 18:
#     print("Вы можете голосовать!")
# else:
#     print("Вы не можете голосовать!")
#
# day = input("Какой сегодня день:")
#
# if day == "суббота" or day == "воскресенье":
#     print("Сегодня выходной!")
# else:
#     print("Сегодня рабочий день.")
#
# child = input("Сколько вам лет:")
# age = 12
# if age < 12:
#     print("Вы ребенок")
# elif age > 12:
#     print("Вы подросток")
# else:
#     print("Вы взрослый человек")
# num = 3
# while num > 0:
#     num -= 1
#     print("I work")
# num = 3
# while num > 0:
#     print("I work")
#
# password = "python"
# count = 3
# while True:
#     user_input = input("Write the password:")
#     count -= 1
#     if user_input == password:
#         print("Вход доступен!")
#     elif count == 0:
#         print("попытки закончились")
#         print("Попробуй через 30 мин")
#     else:
#         print("пароль неверный")
# name = "Alice"
# while True:
#     user_name = input("Введите ваше имя")
#     if user_name == name:
#         print("Здравствуйте,мы вас ждали")
#         break
#     else:
#         print("Здравствуйте")
# num = 4
# if num % 2 == 0:
#     print("Четное")
# else:
#     print("Нечетное")

#
user_num = int(input("Введите число:"))
if user_num % 2 == 0:
    print("Четное")
else:
    print("Нечетное")

# while True:
#     user = input("Ваше имя:")
#     if user == "Стоп":
#         break
#         print("Привет",user)



# word = "python"
# print(word[2])
# print(word[5])
# print(word[0])
#
# text = "Hello world!"
# print(text[6])
#
# text = "Hello world!"
# print(text[:6])

# text = "Испытываемое спутником сопротивление среды и его влияние на высоту орбиты зависит от состояния верхней атмосферы, определяемого активностью Солнца, и от поперечного по отношению к направлению полёта сечения аппарата. «Аэродинамически обтекаемая» форма аппарата начинает сказываться на высотах ниже 150 км. Границы высоты для сверхнизких орбит определяются достаточно условно. В разных источниках верхней границей считается от 300 до 450 км. В качестве нижней границы принимается значение 100 км (линия Ка́рмана) или 120 км — условная высота, на которой космический аппарат, испытывающий сопротивление атмосферы, может совершить один полный оборот вокруг Земли без использования собственного двигателя."
# print(text[-1])
# print(len(text))

# name = "python"
# print(name[0:6:2])
# text = "Kazak"
# print(text[::-1])

# name = "Salta"
# print(name.upper())
# print(name.lower())

# name = input("Введите имя: ").capitalize()
# if name == "max":
#     print("Hello Max")
#
# word = "  hello  "
# word.strip()
# print(word[4:6])

# word = input("Введите текст: ")
# print(word)
# name = "JavaScript444"
# print(name.isdigit())
# print(name.isalnum())
# print(name.isalpha())

#
# print("Пароль должен состоять из цифр и букв")
#
# password = input("Введите пароль: ")
# if password.isdigit() and password.isalpha():
#     print("Вы можете зарегистрироватся")
# else:
#     print("Пароль слишком легкий(")


# text = "home alone"
# print(text.count('o'))
# print(text.find('o'))
#
# animal = "mouse"
# print(animal.startswith("m"))
# print(animal.endswith("e"))
#
# user_name = input("Введите имя:")
# user_email = input("Введите ваш емайл:")
# if not user_email.endswith("@gmail.com"):
#     print("Ваш аккаунт gmail")
# else:
#     print("Ваш аккаунт не gmail")
#
# print("Пароль должен состоять из цифр и букв")
#
# password = input("Введите пароль: ")
# if password.isdigit():
#     print("Пароль слишком легкий(")
# elif password.isalpha():
#     print("Пароль слишком легкий(")
# else:
#     print("u can regatsa")

# UserName - любой
# Password - строго 8 символов, & - один символ, цифры и буквы
# Типы данных
# Цикл while - ?
# Методы строки


# car1 = {"number": "ABC123","color": "red", "speed": 0}
# car2 = {"number": "CBA321","color": "blue", "speed": 10}
#
# def speed(car, amount):
#     car1["speed"] += amount
#     print(f"{car["number"]} разгоняется до {car["speed"]} км/ч")
#
# speed(car1, 30)
# speed(car2, 50)

# class Car:
#     def __init__(self, number, color):
#         self.number = number
#         self.color = color
#
#     def speed(self, amount):
#         self.speed += amount
#         print(f"{car["self.number"]} разгоняется до {car["self.speed"]} км/ч")
#
# car1 = Car( "ABC123","red")
# car2 = Car( "CBC4343", "blue")
# print(car1.number)
# print(car2.number)

#
# class Computer:
#     def __init__(self, monitor, mouse, keyboards):
#         self.monitor = monitor
#         self.mouse = mouse
#         self.keyboards = keyboards
#
# computer = Computer('27d', 'razor', 'logitech')
# computer1 = Computer('20d', 'body', 'ardo')

#
# class UserRegistration:
#     def __init__(self, username, email, password1, password2):
#          self.username = username
#          self.email = email
#          self.password1 = password1
#          self.password2 = password2
#
#
# ratmir = UserRegistration('Ratmir', 'ratmir@gmail.com', 1234)


class Dog:
    def __init__(self, name, color):
        self.name = name
        self.color = color
        self.tricks = []
        self.hp = 50

    def sound(self):
        print("Гав гав!")

    def learn_trick(self, trick):
        self.tricks.append(trick)
        print(self.name, "выучил трюк:", trick)

    def eat(self, eat):
        if self.hp <= 100:
            print("Начинаю есть")
        if eat == "хлеб":
            self.hp += 10
            print(self.name, "Покушала:", eat, "И здоровье стало", self.hp)
        elif eat == "мясо":
            self.hp += 40
            print(self.name, "Покушала:", eat, "И здоровье стало", self.hp)
        elif eat == "стейк":
            self.hp += 50
            print(self.name, "Покушала:", eat, "И здоровье стало", self.hp)


dog1 = Dog('Rex', 'black')
print(dog1.name)
print(dog1.color)
dog1.sound()
dog1.learn_trick("сальто")
dog1.eat("хлеб")
dog1.eat("мясо")
dog1.eat("стейк")
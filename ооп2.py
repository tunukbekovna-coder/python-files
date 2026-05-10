# class Dog:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
# class Cat:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age


# class Animal:
#     def __init__(self, name, age, type, color):
#         self.name = name
#         self.age = age
#         self.type = type
#         self.color = color
#
#     def sound(self):
#         print(f"{self.name} издает звук")
#
# class Dog(Animal):
#     pass
#
# dog1 = Dog( "Willi", 4,"Овчарка", "black")
# print(dog1.name)
# print(dog1.age)
# print(dog1.type)
# print(dog1.color)


# class Animal:
#     def __init__(self, name, type, color):
#         self.name = name
#         self.type = type
#         self.color = color
#
# class Cat(Animal):
#     pass
#
# cat1 = Cat("murka", "домашняя", "white")
# print(cat1.name)
# print(cat1.type)
# print(cat1.color)
#
# class Shark(Animal):
#     pass
#
# shark1 = Cat("Witty", "тупоголовая", "gray")
# print(shark1.name)
# print(shark1.type)
# print(shark1.color)
#
# class Tiger(Animal):
#     pass
#
# tiger1 = Tiger("Titi", "малайская", "orange and black")
# print(tiger1.name)
# print(tiger1.type)
# print(tiger1.color)

# class BankAccount:
#     def __init__(self, name, password, balance):
#         self.name = name
#         self.password = password
#         self._balance = balance #защищенный атрибут
#         self.__balance = balance #приватный атрибут
#
#     def deposit(self):
#         return self.__balance
#
#
# user = BankAccount("Salta", 1234, 100)
# # print(user.balance)
# print(user.deposit())

class Transport:
    def __init__(self, name, speed, number, color):
        self.__name = name
        self.speed = speed
        self.number = number
        self.color = color

    def car(self):
        return self.__name


car1 = Transport("Changan", 100, "ABC123", "черный")
print(car1.car())
print(f" скорость: {car1.speed}, номер: {car1.number}, цвет: {car1.color}")

class Cars(Transport):
    pass

car2 = Cars("Lada", 150, "CBA123", "красный")
print(car2.car())
print(f" скорость: {car2.speed}, номер: {car2.number}, цвет: {car2.color}")

class Cars(Transport):
    pass

car3 = Cars("Toyota", 120, "ABC321", "белый")
print(car3.car())
print(f"скорость: {car3.speed}, номер: {car3.number}, цвет: {car3.color}")

class Cars(Transport):
    pass

car4 = Cars("Camri", 200, "CBA321", "серый")
print(car4.car())
print(f"скорость: {car4.speed}, номер: {car4.number}, цвет: {car4.color}")
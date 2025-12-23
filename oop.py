# 1. Инкапсуляция
class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    def set_age(self, age):
        if age < 0:
            print("Возраст не может быть отрицательным!")
            return
        self._age = age

    def get_age(self):
        return  self._age



p = Person("Zarina", 25)
p.set_age(25)
print(p.get_age())  # Вывод: 25
p.set_age(-5)  # Должна быть ошибка или предупреждение

# 2. Наследование

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "I am an animal"

class Dog(Animal):
    def speak(self):
        return "Woof"

class Cat(Animal):
    def speak(self):
        return "Meow"

dog = Dog("Spike")
cat = Cat("Tom")

print(dog.name, dog.speak())
print(cat.name, cat.speak())

# 3. Полиморфизм

class Vehicle:
    def move(self):
        return "Vehicle is moving"

class Car(Vehicle):
    def move(self):
        return "Car is driving"

class Bicycle(Vehicle):
    def move(self):
        return "Bicycle is pedaling"

def move(vehicle):
    return vehicle.move()

car = Car()
bike = Bicycle()

print(move(car))
print(move(bike))


# 4. Абстракция

from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * pow(self.r, 2)

rect = Rectangle(10, 5)
circle = Circle(7)

print(rect.area())
print(circle.area())

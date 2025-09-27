from abc import ABC, abstractmethod
# 1 Инкапсуляция
class Person:
    __age = 0

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age < 0:
            raise ValueError("Возраст не может быть отрицательными")
        self.__age = age


p = Person()
p.set_age(25)
print(p.get_age())
#p.set_age(-5)
#print(p.get_age())


#2 Наследование
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "i am animal"



class Dog(Animal):

    def speak(self):
        return "Woof"

class Cat(Animal):

    def speak(self):
        return "Meow"

dog = Dog("Buddy")
cat = Cat("Kitty")
print(f"dog {dog.name} says {dog.speak()}\n"
      f"cat {cat.name} says {cat.speak()}")

#3 Полиморфизм

class Vehiclе:
    def move(self):
        return "Vehicle is moving"

class Car(Vehiclе):
    def move(self):
        return "Car is driving"

class Bicycle(Vehiclе):
    def move(self):
        return "Bicycle is pedaling"

#4 Абстракция
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

rect = Rectangle(10, 5)
circle = Circle(7)
print(rect.area())
print(circle.area())

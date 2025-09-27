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
    def init(self, name):
        self.name = name

    def speak(self):
        return "i am animal"



class Dog(Animal):

    def speak(self):
        return "Woof"

class Cat(Animal):

    def speak(self):
        return "Meow"
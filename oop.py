# 1 Инкапсуляция
class Person:
    __age = 0

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age < 0:
            raise ValueError("Возраст не может быть отрицательными")
        self.__age = age





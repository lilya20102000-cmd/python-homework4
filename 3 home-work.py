class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Тварина видає звук")


class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        print(self.name, "каже: Гав")


class Cat(Animal):
    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        print(self.name, "каже: Мяу")


dog = Dog("Бобік")
cat = Cat("Мурчик")

dog.speak()
cat.speak()

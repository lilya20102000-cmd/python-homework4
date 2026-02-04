class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_age(self):
        print("Вік:", self.age)


class Driver(Person):
    def __init__(self, name, age, license_number):
        super().__init__(name, age)
        self.license_number = license_number


driver = Driver("Олег", 20, "AB123456")
driver.show_age()
print("Номер посвідчення:", driver.license_number)

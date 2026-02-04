class Transport:
    def __init__(self, speed):
        self.speed = speed

    def move(self):
        print("Транспорт рухається зі швидкістю", self.speed)


class Car(Transport):
    def __init__(self, speed):
        super().__init__(speed)


class Bike(Transport):
    def __init__(self, speed):
        super().__init__(speed)


car = Car(100)
bike = Bike(20)

car.move()
bike.move()

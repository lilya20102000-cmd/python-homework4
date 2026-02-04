class Device:
    def turn_on(self):
        print("Пристрій увімкнено")

    def turn_off(self):
        print("Пристрій вимкнено")


class Phone(Device):
    pass


class Laptop(Device):
    pass


phone = Phone()
laptop = Laptop()

phone.turn_on()
laptop.turn_off()

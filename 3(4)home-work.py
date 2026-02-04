class ProgrammingLanguage:
    def __init__(self, name):
        self.name = name

    def say_hello(self):
        print("Привіт! Я мова", self.name)


class PythonLang(ProgrammingLanguage):
    def __init__(self):
        super().__init__("Python")


class JavaLang(ProgrammingLanguage):
    def __init__(self):
        super().__init__("Java")


python = PythonLang()
java = JavaLang()

python.say_hello()
java.say_hello()

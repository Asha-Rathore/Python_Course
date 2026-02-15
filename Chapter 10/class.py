class Employee:
    language = "Python"
    salary = 5000000

    def __init__(self, name, salary, language): #dunder method which is automatically called
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creating an object")

    def getInfo(self):
        print(f"The language is {self.language} and the salary is {self.salary}")

    @staticmethod #when the method doesn't use parameter
    def greet():
        print("Guten Morgen")

asha = Employee("Asha", 7000000, "JavaScript")
asha.name = "Asha"
print(asha.name, asha.language, asha.salary)

nelson = Employee("Nelson", 7000000, "JavaScript")
nelson.name = "Nelson"
nelson.language = "German"
print(nelson.name, nelson.language, nelson.salary)

nelson.getInfo()
nelson.greet()
Employee.getInfo(nelson)

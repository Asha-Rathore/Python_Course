class Employee:
    company = "Binate"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")

class Programmer(Employee):
    def showLanguage(self):
        print(f"The name is {self.name} and good in {self.language} language")


a = Employee()
b = Programmer()

print(a.company, b.company)
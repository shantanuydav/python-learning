# inheritance

class employee:
    company= "hcl"
    name= "shantanu"
    salary= 1000000
    def show(self):
        print(f"the name of the employee is{self.name} and the salary is {self.salary}")
class coder:
    language= "python"
    def lang(self):
        print(f"the language of the coder is {self.language}")
class programmer(employee, coder):
    company="hcl tech"
    def showlang(self):
        print(f"the name of programmer is {self.name} and good in the language {self.language}")
a=programmer()
b=coder()
# b.show()  // it will run because coder is not a child of employee
a.show()
a.lang()
a.showlang()

# multilevel inheritance

class employee:
    name="shantanu"
    def emp(self):
        print(f"the name of the employee {self.name}")
class pay(employee):
    salary=1000000
    def sal(self):
        print(f"the salary of {self.name} is {self.salary}")
class post(pay):
    position= "developer"
    def pos(self):
        print(f"the position of {self.name} is {self.position}")
a= employee()
b= pay()
c=post()
c.emp()
c.sal()
c.pos()
# a.pos() // it will not run becuase a is pasents not child
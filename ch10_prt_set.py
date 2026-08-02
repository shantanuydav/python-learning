# create a class "programmer" for storing information of few programmer working at microsoft. 

class programmer:
    company= "microsoft"
    def __init__(self, name, salary, addrres_pin, position ):
        self.name= name
        self.salary= salary
        self.addrres_pin= addrres_pin
        self.position= position
s=programmer("shantanu", 800000, 811317, "developer")
print(f"name= {s.name}\n company= {s.company}\n salary= {s.salary}\n pin= {s.addrres_pin}\n position= {s.position}")
k=programmer("kunal", 800000, 811301, "testing")
print(f"name= {k.name}\n company= {k.company}\n salary= {k.salary}\n pin= {k.addrres_pin}\n position= {k.position}")
h=programmer("harsh", 700000, 811405, "hr")
print(f"name= {h.name}\n company= {h.company}\n salary= {h.salary}\n pin= {h.addrres_pin}\n position= {h.position}")


# write a class "calculator" capable of finding square, cube and square root of a number. 

import math
class calculator:
    def __init__(self , n):
        self.n=n
    def square(self):
        print("the square of no. is", self.n*self.n)
    def cube(self):
        print("the cube of the no. is ", self.n*self.n*self.n)
    def squareroot(self):
        math.sqrt(self.n)
        print(f"the square root of no. is  {math.sqrt(self.n)}" )
a= calculator(16)
a.square()
a.cube()
a.squareroot()


# add a staticmethod in the problem "write a class "calculator" capable of finding square, cube and square root of a number. "
# to greet the user "hello".

import math
class calculator:
    def __init__(self , n):
        self.n=n
    def square(self):
        print("the square of no. is", self.n*self.n)
    def cube(self):
        print("the cube of the no. is ", self.n*self.n*self.n)
    def squareroot(self):
        math.sqrt(self.n)
        print(f"the square root of no. is  {math.sqrt(self.n)}" )
    @staticmethod
    def hello():
        print("hello")
a= calculator(16)
a.hello()
a.square()
a.cube()
a.squareroot()


# write a class "train" with has method to book a ticket, get status(no. of seats) and get fare information of train.

class train:
    def __init__(self, nameoftrain, numberofseats, fare):
        self.nameoftrain= nameoftrain
        self.numberofseats= numberofseats
        self.fare= fare
    def bookticket(self):
        if (self.numberofseats>=1):
            print("your ticket is booked")
        else:
            print("no seat is available in the train")
    def getstatus(self):
        print(f"the number of seats available in the train is {self.numberofseats}")
    def getfareinfo(self):
        print(f"the fare of the train is {self.fare}")
a= train("rajdhani express", 0, 500)
a.bookticket()  
a.getstatus()
a.getfareinfo()


# create a class (2-d vector) and use it to create another class representing a 3-d vector. 

class twodvector:
    def __init__(self, i, j):
        self.i= i
        self.j= j

    def show(self):
        print(f"the 2-d vector is {self.i}i + {self.j}j")

class threedvector(twodvector):
    def __init__(self, i, j, k):
        super().__init__(i, j)
        self.k= k
    def show(self):
        print(f"the 3-d vector is {self.i}i + {self.j}j + {self.k}k")
a=twodvector(1,2)
b=threedvector(3,4,6)
b.show()
a.show()


# create a class 'pets' from the class 'animals' and further create a class 'dogs' from 'pets'. add the method 'bark' to class 'dogs'

class animals:
    pass
class pets(animals):
    pass
class dogs(pets):
    method= "barks"
    def a(self):
        print(f"dogs are the pet animal with use to {self.method}")
# dogs().a() or
b=dogs()
b.a()


# create a class 'employee' and add salary and increment properties to it.
# write a method 'salaryafterincrement' method with a @proterty decorator with a setter which change the value of the 
# increment based salary.


class employee: 
    # def __init__(self, salary, increment):
    salary= 1000
    increment= 10

    @property
    def salaryafterincrement(self):
        return self.salary + (self.salary * self.increment)/100

    @salaryafterincrement.setter
    def salaryaftincrement(self, value):
        self.increment= value
a= employee()
print(a.salaryafterincrement)


# write a class "complex" to represent complex numbers, along with overloaded operators '+' and '*' which adds and multiplies them. 


class complex:
    def __init__(self, r, i):
        self.r= r
        self.i= i
    def __add__(self, other):
        return complex(self.r+ other.r, self.i+ other.i)
    def __mul__(self, other):
        return complex(self.r*other.r, self.i*other.i)
    def __str__(self):
        return f"{self.r} + {self.i}i"
other= complex(5,7)
a=complex(2,5)
print(a+other)
print(a*other)


# write a class 'vector' representing vector of n dimensions. overload the '+' and '*' operates which calculates the sum and 
# the dot(.) product of them.

class vector:
    def __init__(self, x, y, z):
        self.x= x
        self.y= y
        self.z= z
    def __add__(self, other):
        return vector(self.x + other.x, self.y+other.y, self.z+other.z)
    def __mul__(self, other):
        return vector(self.x * other.x, self.y*other.y, self.z*other.z)
    def __str__(self):
        return f"vector {self.x}, {self.y}, {self.z}"
other= vector(7,6,3)    
a=vector(4,2,9)
print(a*other)
print(a+other)


# write __str__() method to read the vector as following:(assume dimension 3 in the problem)
#      4i+9j+7k
 

class vector:
    x=7
    y=9
    z=7
    def __str__(self):
        return f"{self.x}k + {self.y}j + {self.z}k"
a=vector()
print(a.__str__())
 

# override the __len__() method on the vector problem 5 to display the demension of the vector.  


class vector:
    def __init__(self, l):
        self.l=l
    def __len__(self):
        return len(self.l)
a=vector([4,6,5])
print(len(a))
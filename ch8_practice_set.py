# write a program to greet a user with "good morning" using function. 

def greets():
    print("good morning")

greets()


# write a program usings functions to find the greatest of three no.

a=int(input("enter the no.: "))
b=int(input("enter the no.: "))
c=int(input("enter the no.: "))
def greatestno():
    if(a>b and a>c):
        print("thr greatest no. is ", a)
    elif(b>a and b>c):
        print("the greatest no. is ", b)
    elif(c>a and c>b):
        print("the greatest no. is ", c)
    else:
        print("error")
greatestno()

# write a python program using function to convert celsius to fahrenhit.

a=int(input("enter the temperature in 'C: "))
def c_to_f():
    print((a*1.8)+32)
c_to_f()


# write a recursive function to calculate the sum of first n natural no.

n=int(input("enter the n th no.:  "))
def output(n): 
    if(n == 1):
        return 1
    return output(n-1) +n
print(output(n))

'''write a program to print first n line of the following patern.
***
**
* for n=3'''


def patern(n):
    if(n == 0):
        return
    print("*"*n)
    return patern(n -1)
patern(7)


# write a program which converts inch into cms.

inch= int(input("enter the inch: "))
def inch_to_cm():
    print(2.54*inch)
inch_to_cm()


# write a program to print the multiplication table of given no. 


def multiply(n):
    for i in range(1,11):
        print(n,"*",i,"=",n*i)
multiply(7)


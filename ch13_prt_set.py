# write a program to input name, marks and phone no. of a student and format it using format function like below:
# "the name of the student is _____, this marks is_____, and the phone number is ____"


a= input("enter the name  ")
b= int(input("enter the marks  "))
c= input("enter the phone no.  ")

s= "the name of the student is {}, this marks is {}, and the phone number is {}".format(a,b,c)
print(s)


# a list contains a multiplication table of 7. write a program to convert it to vertical string of sting of same number.

table= [str(7*i) for i in range(1,11)]
s="\n".join(table)
print(s)


# write a program to filter a list of numbers with is are divisible by 5.

l=[2,4,5,8,9,11,15,18,21,30,32,40]
def div5(n):
    if n%5==0:
        return True
    else:
        return False
f= list(filter(div5,l))
print(f)


# write a program to find the maximun of the number in the list using the reduce function

from functools import reduce
l=[2,4,5,8,9,11,15,178,21,30,32,40]
def greater(a,b):
    if a>b:
        return a
    else:
        return b
print(reduce(greater, l))




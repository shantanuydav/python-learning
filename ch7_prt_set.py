# write a program to print 1 to 50 using while loop.

i=1
while(i<=50):
    print(i)
    i=i+1

 # write a program to print an items of list using while loop.

list=[1,5,8,"shantanu","python","bihar"]
i=0
while(i<len(list)):
    print(list[i])
    i=1+i
    
# write a program to print 1 to 50 using for loop. 

for i in range(1,51):
    print(i)


# write a program to print an items of list using while loop.

list=[1,5,8,"shantanu","python","bihar"]
for i in list:
    print(i)


# write the program to print multiplication table of the given no using for loop.


a= int(input("enter the no. of table you want:"))
for i in range (1,11):
    print(a,"X",i,"=",a*i)

# write a program to greet all the people name starts for "S" stored in the list.

list=["shanu", "shantanu", "himanshu", "harsh"]
for i in list:
    if(i.startswith("s")):
        print("good morning", i)


# write the program to print multiplication table of the given no using while loop.

a=int(input("enter the no. of table you want: "))
i=1
while(i<=10):
    print(a, "X", i, "=", a*i)
    i=i+1
 

# write to program to find that the given no. is prime or not.

a= int(input("enter the no.: "))
for i in range(2,a):
    if(a%i==0):
        print("no. is not prime no.")
        break
    else:
        print("no. is  a prime no. ")
        break


# write a program to find the sum of first n natural no. using while loop.

a= int(input("enter no.: "))
i=0
b=0
while(i<=a):
    # b+=i
    b=b+i
    i=i+1
print(b)


# write a program to find the factorial of the given no. using for loop.


a= int(input("enter no.: "))
b=1
for i in range(1, a+1):
    b=b*i
print("the factorial of",a,"is", b)

''' write the program to print the following star pattern
  *
 ***
***** for n= 3 '''

n=int(input("enter the n: "))

for i in range(1,n+1):
    a= n-i
    print(" "* a, end="")
    print("*"*(2*i-1), end="")
    print("\n")
    
'''write the program to print the following star pattern
*
***
***** for n= 3 '''

n=int(input("enter the n: "))
for i in range(1,n+1):
    print("*"*i)


'''write the program to print the following star pattern
***
* *
*** for n= 3 
box of star'''

n=int(input("enter the n: "))
for i in range(1,n+1):
    if(i==1 or i==n):
        print("*"*n)
    else:
        print("*", end="")
        print(" "*(n-2), end="")
        print("*", end="")
        print("\n")


# write a program to print multiplication table of n using for loop in reverse order. 


a= int(input("enter the no. of table you want:"))
for i in range (1,11):
    print(a,"X",11-i,"=",a*(11-i))
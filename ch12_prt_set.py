# write the program to open the three file 1.txt, 2.txt, 3.txt if any of these files are not present, a message without exiting 
# the program must be printed prompting the same.


try:
    with open("pyth/1.txt","r") as f:
        print(f.read())
except Exception as e:
    print(e)
    print("file 1 not found")
try:
    with open("pyth/2.txt","r")as f:
        print(f.read())
except Exception as e:
    print(e)
try:
    with open("pyth/3.txt", "r") as f:
        print(f.read())
except Exception as e:
    print(e)


# write a program to print third, fifth, and seventh element from the list using enumerate function.

l= [2,8,"shantanu", 9,21,7,811317]
for i, item in enumerate(l):
    if i==2 or i==4 or i==6:
        print(item)


# write a list comperhension to print a list which contains the multiplication table of a user entered number.


n=int(input("enter the number: "))
table=[n*i for i in range(1,11)]
print(table)


# write a program to display a/b where a and b are integers. if b=0 display infinite by handling the ZeroDivisionError. 

try:
    a= int(input("enter the dividend: "))
    b= int(input("enter the divisor: "))
    print(a/b)
except ZeroDivisionError as v:
    print("∞")

except Exception as e:
    print(e)

print("shantanu")


# store the multiplication table generated in problem 3 in file name table.txt

n=int(input("enter the number: "))
table=[n*i for i in range(1,11)]
with  open("pyth/table.txt", "a") as f:
    f.write(f"the table of {n}: {table} \n")


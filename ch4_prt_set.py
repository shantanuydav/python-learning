# write a program to store seven fruits in the entered by the user.

fruits=[input("enter 1 fruit:"), input("enter 2 fruit:"), input("enter 3 fruit:"),input("enter 4 fruit:"),input("enter 5 fruit") ,input("enter 6 fruit") ,input("enter 7 fruit") ]
print(fruits)
# or
fruits=[]
f1= input("enter 1 fruit:")
fruits.append(f1)
f2= input("enter 2 fruit:")
fruits.append(f2)
f3= input("enter 3 fruit:")
fruits.append(f3)
f4= input("enter 4 fruit:")
fruits.append(f4)
f5= input("enter 5 fruit:")
fruits.append(f5)
f6= input("enter 6 fruit:")
fruits.append(f6)
f7= input("enter 7 fruit:")
fruits.append(f7)
print(fruits)

# write a program to accept the marks of 6 students and display in sorted manner.

marks= []
m1 = int(input("enter marks :"))
marks.append(m1)
m2 = int(input("enter marks :"))
marks.append(m2)
m3 = int(input("enter marks :"))
marks.append(m3)
m4 = int(input("enter marks :"))
marks.append(m4)
m5 = int(input("enter marks :"))
marks.append(m5)
m6 = int(input("enter marks :"))
marks.append(m6)
marks.sort()
print(marks)

# write a program to sum a list with 4 numbers.
a = [9,5,7,3]
print(sum(a))

# write a program to count numbers of zero in tuple a. 
a = (7,0,8,0,0,9)
b=a.count(0)
print(b)
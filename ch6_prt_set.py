# write a program to print yes when age entered by the user is grater than or equals to 18 else print no.


a= int(input("enter your age:"))
if(a>=18):
    print("Yes")
else:
    print("no")

# write a program to find the greatest of 4 number entered by the user.

a= int(input("enter the no. 1:"))
b= int(input("enter the no. 2:"))
c= int(input("enter the no. 3:"))
d= int(input("enter the no. 4:"))

if(a>b and a>c and a>c):
    print(a, "is the greatest no.")
elif(b>a and b>c and b>d):
    print(b, "is the greatest no.")
elif(c>a and c>b and c>d):
    print(c, "is the greatest no.")
elif(d>a and d>b and d>c):
    print(d, "is the greatest no.")

# write a program to find out wheather a student has passed or failed if it required a total of 40% and least 33% in each 
# subject to pass. assume 3subjects and take marks as an input from the user.

s1= int(input("enter the marks of first subject:"))
s2= int(input("enter the marks of second subject:"))
s3= int(input("enter the marks of third subject:"))

total= ((s1+s2+s3)/300*100)

if("s1<=33" and "s2<=33" and "s3<=33"):
    print("fail")
elif(total<=40):
    print("fail")
else:
    print("pass")

# a spamcomment is defined as a text containing following keywords: "make a lot of money","buy now", "subscribe this", 
# "click this". write a program to dectect these spams.


l1 =("make a lot of money")
l2= ("buy now")
l3= ("subscribe")
l4= ("click this")
a = input("enter the message:")
if(l1 in a or l2 in a or l3 in a or l4 in a):
    print("spam")
else:
    print("not spam")

# write a program to find whether a username contains less than 10 characters or not.

a= input("enter the username:")
if(len(a)<10):
    print("characters of username is less than 10")
else:
    print("characters of username is not less than 10")

# write a program which finds out whether a given name is present in a list or not.


names=["shanu","shantanu","shubham","shubhankar","kunal","keshev","sourabh","manish","sumit",]
b=input("enter the name:")
if(b in names):
    print("the name is in the list")
else:
    print("the name is not in the list")

# write a program to calculate the grade of the student from this marks from the following scheme:
#  90-100>= A+
#  80-90>= A
#  70-80>= B+
#  60-70>= B
#  50-60>= C+
#  40-50>= C 
#  40> f


a= int(input("enter the marks:"))
if(a>100):
    print("invalid input")
elif(90<a<=100):
    print("grade A+")
elif(80<a<=90):
    print("grade A")
elif(70<a<=80):
    print("grade B+")
elif(60<a<=70):
    print("grade B")
elif(50<a<=60):
    print("grade C+")
elif(40<a<=50):
    print("grade C")
else:
    print("grade F")

# write a program to find out whether a given post is talking about "shanu" or not.

a= input("emter the post:")
b= "shanu"
if(b in a):
    print("post is talking about shanu")
else:
    print("post is not talking about shanu")
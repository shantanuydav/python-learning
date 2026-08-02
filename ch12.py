# match case 

def status(self):
    match self:
        case 200:
            return "ok"
        case 400:
            return "not found"
        case 500:
            return "internal server error"
        case _:
            return "unknown status"
print(status(900))


# expection

try:
    a= int(input("enter the number: "))
    print(a)
except Exception as e:
    print("the input is not int")


# rase Exception


a=int(input("enter the number: "))
b=int(input("enter the number: "))
if b==0:
    raise ZeroDivisionError("we cann't divide by 0")
else:
    print(a/b)


# try else

try:
    a=int(input("enter the number: "))
    print(a)
except Exception as j:
    print("please enter the integers")
else:
    print(a*a)


try:
    a=int(input("enter the number: "))
    print(a)
except Exception as s:
    print("please enter integers")
finally:
    print("its final")
# write a python program to display a user entered name followed by the good afternoon.

a = input("enter the name:")
print(f"good afternoon {a}")
print("good afternoon", a)

# write a python program to fill the letter letter template given with name and date

a= input("enter the name:")
b=input("enter the date:")
print(f'''letter=''
      dear {a}
      you are selected
      {b}
      ''''')
# or 
letter= '''dear <|name|>
you are selected
<|date|>'''
print(letter.replace("<|name|>", "shantanu").replace("<|date|>", "10/07/2026"))

# write a program to detect double space in a string

a= "this is a program  to find double space  in a string  "
print(a.find("  "))

# write a program to detect single space in a string

a= "this is a program  to find double space  in a string  "
print(a.find(" "))

# write a program to format the letter using escape sequence characters.

a ="Dear user,\n this course is good enough to learn python.\n Thanks"
print(a)
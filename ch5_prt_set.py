# write a program to create a dictionary of hindi words with values as thier english translation. Provide user option to look it up.

# a={
#     "namaste": "hello",
#     "haan": "yes",
#     "nhi": "no",
#     "kripya":"please",
#     "dhanyabad":"thank you",
#     "pani": "water",
#     "khana":"food",
#     "ruko":"stop",
#     "acha":"good",
#     "bura":"bad"
# }
# b= input("enter hindi word:")
# print(a[b])

# # write a program to input 8 no.s from the user and display all the unique no.s(once).

# a=set()
# a.add(int(input("enter the no:")))
# a.add(int(input("enter the no:")))
# a.add(int(input("enter the no:")))
# a.add(int(input("enter the no:")))
# a.add(int(input("enter the no:")))
# a.add(int(input("enter the no:")))
# a.add(int(input("enter the no:")))
# a.add(int(input("enter the no:")))
# print(a)

# length of the set.

s= set()
s.add(20)
s.add(20.0)
s.add('20')
print(s)
print(len(s))

# write a empty dictionary. allow 4 frends to enter thier favorite language as the value and name as a key. assume that names are unique.

a={}
name= input("enter the name:")
lang= input("enter the language:")
a.update({name:lang})
name= input("enter the name:")
lang= input("enter the language:")
a.update({name:lang})
name= input("enter the name:")
lang= input("enter the language:")
a.update({name:lang})
name= input("enter the name:")
lang= input("enter the language:")
a.update({name:lang})
print(a)
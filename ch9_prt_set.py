# write a program to read the the text from a given file 'practice1.txt' and find out wheater it contains the word 'shantanu'
#  or not.


f = open("practice1.txt", "r")
content = f.read()
if "shantanu" in content:
    print("The word 'shantanu' is present in the file.")
else:
    print("The word 'shantanu' is not present in the file.")
f.close()


# the game() function in the program lets a user play the game and returns the score as an integer.you need to read a 
# file "highscore.txt" which is either blank or contains previous high score.  you need to write the program to update the
#  high score whenever the the game() function breaks the high score.


import random

def game():
    score= random.randint(0,100)
    print("your score= ", score)
    with open("pyth\highscore.txt") as f:
        highscore=f.read()
        if (highscore!=""):
            highscore=int(highscore)
        else:
            highscore=0
    if(score>highscore):
        with open("pyth\highscore.txt", "w") as f:
            f.write(str(score))
    return score

game()

with open("pyth\highscore.txt", "r") as f:
    a= f.read()
    print("high score= ", a)



# write a program to genrate multiplication table from 2 to 20. and write in different file.


def table(n):
    a=""
    for i in range(1,11):
        a +=(f"{n}X{i}={n*i}\n")
    with open(f"pyth/table_{n}.txt", "w") as f:
        print(f"{n}X{i}={n*i}")
        f.write(a)
for i in range(2,21):
    table(i)


# a file contains a word "donkey" multiple times. you need to write a program to replace the word with #### by updating the same file.
# in file practice1

with open("pyth/practice1.txt", "r") as f:
    word= f.read()
newword= word.replace("donkey", "####")
with open("pyth/practice1.txt", "w") as f:
    f.write(newword)


# write a program to mine a practice1.txt file and find whether it contains python or not.

with open("pyth/practice1.txt") as f:
    a= f.read()
if ("python" in a):
    print("yes python is present in file")
else:
    print("no python is not present in file")


# write a program to make a copy of the text in table_4.txt

with open("pyth/table_4.txt", "r") as f:
    a= f.read
with open("pyth/practice1.txt", "w") as f:
    f.write(str(a))
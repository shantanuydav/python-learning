# develop the game: stone, paper, scissor



you= input("enter your input(stone, paper, scissor):")
if you =="stone"or "paper"or "sciccor":
    print("you=", you)
else:
    print("invalid input")

import random
computer=("stone","paper", "scissor")
d=random.choice(computer)
print("computer=",d)

if(you=="stone" and d=="stone") or (you=="paper" and d=="paper") or (you=="scissor" and d=="scissor"):
    print("It's draw.")
elif(you=="stone" and d=="scissor") or (you=="paper" and d=="stone") or(you=="scissor" and d=="paper"):
    print("you win.")
elif (you=="stone" and d=="paper") or (you=="paper" and d=="scissor") or (you=="scissor" and d=="stone"):
    print("you lose.")
else:
    print("wrong input")
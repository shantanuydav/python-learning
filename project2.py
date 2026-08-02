# We are going to write the program that genrates the random number and ask the user to guess the number.
# If the player's guess is higher the number, the program displays the "lower number please". Similarly if the player's 
# guess is lower than the number, the program displays "higher number please". when the player guess the right number the 
# program displays "right guess" and also display the total number of guesses the player use to guess the number.






import random
b=random.randint(1,10000)

def guess():
    count=0
    while True:
        a=int(input("Enter the number: "))
        count+=1
        if (a>b):
            print("Lower number please")
        elif(a<b):
            print("Higher number please")
        else :
            print("You got the number in", count, "gusses")
            break
    
        



guess()
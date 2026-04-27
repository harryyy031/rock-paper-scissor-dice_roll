import random

def dice():
    while True:
        will=input("Do you want to play \n 1. Yes y \n 2.  No n ")
        if will =="y":
            computer_roll = random.randint(1,6)
            user_roll = random.randint(1,6)
            print(f"You rolled {user_roll}")
            print(f"Computer rolled {computer_roll}")
            if user_roll>computer_roll:
                print("You Won")
            elif user_roll<computer_roll:
                print("Computer Won")
            else: print("Its a Tie !")
        elif will=="n":
            break
        else:print("Enter valid arguement")

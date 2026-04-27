import random
def rockpaper():


    while True:
        will=input("Do you want to play \n 1. Yes y \n 2.  No n ")
        if will =="y":
            choices = ["stone", "paper", "scissors"]
            user = input("Enter stone, paper, or scissors: ").lower()
            computer = random.choice(choices)
            if user in choices:
                if user==computer:print("Its a Tie")
                elif( user=="stone" and computer=="scissors") or (user=="paper" and computer=="stone")or (user=="scissors" and computer=="paper"):
                    print("You Win")
                else: print("Computer Wins")
        elif will=="n":
            exit()
        else:print("Enter valid arguement")


1
from dice import *
from rockpaper import *

import os
while True:
        print("Which game do you want to play")
        print("\n1. Stone – Paper – Scissors ")
        print("\n2. Dice Roll Game ")
        print("\n3. Exit")
        choice = input("Enter your choice: ")
        if choice.isdigit():
            choice = int(choice)
            if   choice ==1: rockpaper()
            elif choice ==2: dice()

            elif choice ==3: 
                print("Thank you Playing") 
                break
            else:  print("Enter a Valid Number Man")
                
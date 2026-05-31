# WRITE A PYTHON PROGRAM TO MAKE A COIN TOSS GAME. THE  USER SHOULD ENTER A CHOICE AND IF IT MATCHES THE COMPUTER'S
#CHOICE, THEN THE USER WINS OR HE LOSES



import random
r=random.choice(["HEADS","TAILS"])
guess=input("ENTER HEADS OR TAILS::   ")
print("COIN::  ",r)
if r.lower()==guess.lower():
    print("you won!!!")
else:
    print("you lost!!! BETTER LUCK NEXT TIME....")
    

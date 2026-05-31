# WRITE A PYTHON PROGRAM  TO MAKE A ROCK PAPER SCISSOR GAME


import random
c=['rock' , 'paper' , 'scissor']
cs=random.choice(c)
u=input("ENTER YOUR CHOICE::    ")
print("COMPUTER CHOSE::  ",cs)
if cs==u:
    print("DRAW!!")
elif (u== 'rock' and cs== 'scissor') or (u=='paper' and cs=='rock') or (u=='scissor' and cs=='paper'):
    print("YOU WIN!!!")
else:
    print("YOU LOSE!!! BETTER LUCK NEXT TIME......")

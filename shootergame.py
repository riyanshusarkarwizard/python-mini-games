#Write a Python game where the player shoots enemy spaceships and earns points.


import random
score=0
lives=3
print("🚀 SPACE SHOOTER 🚀")
while lives >0:
    g=random.randint(1,6)
    s=int(input("PLEASE ENTER THE SHOOT NUMBER BETWEEN 1 AND 6::   "))
    if g==s:
        print("Enemy Destroyed 💥")
        score=score+10
    else:
        print("MISSED  ❌")
        lives=lives-1
    print("SCORE::   ",score)
    print("LIVES::    ",lives)
print("GAME OVER")

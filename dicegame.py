#WRITE A PYTHON PROGRAM TO MAKE A DICE STIMULATION GAME.


import random
while True:
    input("Press Enter to roll dice")
    print("Dice:", random.randint(1, 6))
    ch = input("Roll again? (y/n): ")
    if ch.lower() != 'y':
        break

import random

print("===================")
print("Rock Paper Scissors")
print("===================")

print("1) ✊")
print("2) ✋")
print("3) ✌")
print("4) 🦎")
print("5) 🖖")

player = 0
while player != 1 or player != 2 or player != 3 or player != 4 or player != 5:
    player = int(input("Pick a number from 1 to 5\n"))
    if player == 1:
        print(f"Pick a number: {player}")
        print("You chose: ✊")
        break
    elif player == 2:
        print(f"Pick a number: {player}")
        print("You chose: ✋")
        break
    elif player == 3:
        print(f"Pick a number: {player}")
        print("You chose: ✌")
        break
    elif player == 4:
        print(f"Pick a number: {player}")
        print("You chose: 🦎")
        break
    elif player == 5:
        print(f"Pick a number: {player}")
        print("You chose: 🖖")
        break
    else:
        print("Try again")
        continue

computer = random.randint(1, 5)
if computer == 1:
    print("CPU chose: ✊")
elif computer == 2:
    print("CPU chose: ✋")
elif computer == 3:
    print("CPU chose: ✌")
elif computer == 4:
    print("CPU chose: 🦎")
elif computer == 5:
    print("CPU chose: 🖖")

if player == 1 and computer == 3 or player == 2 and computer == 1 or player == 3 and computer == 2 \
        or player == 1 and computer == 4 or player == 4 and computer == 5 or player == 5 and computer == 3\
        or player == 3 and computer == 4 or player == 4 and computer == 2 or player == 2 and computer == 5\
        or player == 5 and computer == 1:
    print("The player won!")
elif player == 3 and computer == 1 or player == 1 and computer == 2 or player == 2 and computer == 3 \
        or player == 4 and computer == 1 or player == 5 and computer == 4 or player == 3 and computer == 5\
        or player == 4 and computer == 3 or player == 2 and computer == 4 or player == 5 and computer == 2\
        or player == 1 and computer == 5:
    print("The computer won!")
else:
    print("It's a tie!")







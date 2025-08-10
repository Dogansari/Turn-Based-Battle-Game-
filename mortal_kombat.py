import random

player1 = input("Enter name for Player 1: ")
player2 = input("Enter name for Player 2: ")


health = {player1: 100, player2: 100}


first = random.randint(1, 2)
if first == 1:
    turn = player1
    other = player2
else:
    turn = player2
    other = player1

print(f"{turn} starts the game first!")

while health[player1] > 0 and health[player2] > 0:
    print(f"\nIt's {turn}'s turn. Health: {health[turn]}")
    try:
        damage_input = int(input(f"{turn}, enter your attack power (10-30): "))
    except ValueError:
        print("Invalid input! Please try again.")
        continue
    if damage_input < 10 or damage_input > 30:
        print("Attack power must be between 10 and 30!")
        continue

    damage = random.randint(10, 30)
    health[other] -= damage
    print(f"{turn} dealt {damage} damage to {other}!")

    if health[other] <= 0:
        print(f"\n{other}'s health is depleted! {turn} wins!")
        break

    turn, other = other, turn

import random

print("=== Welcome to Dice Duel! ===")
print()

player_score = 0
enemy_score = 0

while player_score <= 5 and enemy_score <= 5:
    player_roll = random.randint(1, 6)
    print(f"Player rolled a: {player_roll}")
    enemy_roll = random.randint(1, 6)
    print(f"Enemy rolled a: {enemy_roll}")

    if player_roll > enemy_roll:
        if player_roll == 6:
            player_score += 2
            print("Critical hit! Player gets 2 points!")
        else:
            player_score += 1
        print("Player wins this round!")
    elif player_roll < enemy_roll:
        if enemy_roll == 6:
            enemy_score += 2
            print("Critical hit! Enemy gets 2 points!")
        else:
            enemy_score += 1
        print("Enemy wins this round!")
    else:
        print("It's a tie this round!")

    print(f"Current scores:\nPlaer: {player_score} | Enemy: {enemy_score}")
    print()

if player_score > enemy_score:
    print("Player wins this fight!")
elif player_score < enemy_score:
    print("Enemy wins this fight!")
else:
    print("We have a tie this fight!")

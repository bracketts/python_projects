import random

print("=== Welcome to the Guessing Game! ===")
print()

secret_number = random.randint(1, 100)

while True:
    try:
        guess = int(input("Guess a number: "))
    except ValueError:
        print("Please enter a valid integer.")
        continue

    if guess > secret_number:
        print("Too high!")
    elif guess < secret_number:
        print("Too low!")
    elif guess == secret_number:
        print(f"The secret number was {secret_number}, you win!")
        break
    print("Try again!")
    print()

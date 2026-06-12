import random

print("=== Welcome to the Coin Flip Game! ===")
print()

_ = input("Press [Enter] to begin!")

heads = 0
tails = 0

for _ in range(5):
    coin = random.choice(["Heads", "Tails"])
    if coin == "Heads":
        print("Heads!")
        heads += 1
    else:
        print("Tails!")
        tails += 1

print()
if heads > tails:
    print("Heads wins!")
elif heads < tails:
    print("Tails wins!")
else:
    print("It's a tie!")

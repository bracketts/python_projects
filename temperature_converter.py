print("=== Welcome to the Temperature Converter ===")

while True:
    print("Please choose a unit to convert:")
    try:
        choice = float(input("Choose [1] for Celsius or [2] for Fahrenheit:"))
    except ValueError:
        print("Enter 1 or 2 to continue: ")
        print()
        exit = input("Press [q] only to exit.")
        if exit == "q":
            break
        continue

    if choice == 1:
        temp1 = float(input("Enter the amount of °C: "))
        fahrenheit = (temp1 * 9 / 5) + 32
        print(f"{temp1}°C equals {fahrenheit}°F.")
    elif choice == 2:
        temp2 = float(input("Enter the amount of °F: "))
        celsius = (temp2 - 32) * 5 / 9
        print(f"{temp2}°F equals {celsius}°C")

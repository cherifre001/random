from random import randint

print("Welcome to the Dice Roller!")
print("Available dice: d4, d6, d8, d10, d12, d20")

die_sides = int(input("Which die would you like to roll? (Enter 4, 6, 8, 10, 12, or 20): "))

# a sigle equals sign '=' assigns right to left
# a double equals '==' checks and returns true or false if left is equal to right

# ToDo: add ors with 8, 10, 12, 20
if die_sides == 4 or die_sides == 6 or die_sides == 8 :
    die_result = randint(1, die_sides)
    print(f"you rolled a d{die_sides}: {die_result}")
else:
    print("Sorry, that's not a valid die type.Please run the program again.")

print("All done!")

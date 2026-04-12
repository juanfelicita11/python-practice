# Ask birth year, calculate age, tell them if they can vote (18+)

birth_year = int(input("What year were you born? "))

age = 2026 - birth_year

if age >= 18:
    print("You are " + str(age) + " years old, you can vote!")
else:
    print("You are " + str(age) + " years old, you cannot vote yet.")
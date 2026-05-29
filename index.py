import random
# picking a secret number
secret_number = random.randint(1, 50)
attempts = 5

print("Welcome to the Number Gussing Game!")
print("I'am thinking of a number between 1 to 50. You have 5 attempts.")

while attempts > 0:
    hearts = ""
    for i in  range(attempts):
        hearts += "❤️"
    print("\n Remaining lives: {hearts}")

    guess = int(input("Enter your guess: "))

# hint system
diffrence = abs(secret_number - guess)

if guess == secret_number:
    print("🎉 Congralutions! You have Guessed the secret number {secreat_number}!")
else:
    attempts -= 1

    if diffrence > 20:
        print("Hint: Ice Cold 🧊")
    elif diffrence > 10:
        print("Hint: Cold ❄️")
    elif diffrence > 5:
        print("Hint: Warm 🔥")
    else:
        print("Hint: Hot 🥵")

if attempts == 0:
    print("\nGame Over ! You ran out of attempts.")
    print("The secret number was:")
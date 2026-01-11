import random

number = random.randint(1, 100)

attempts = 0

while True:
    guess = int(input("Please enter your guess: "))
    attempts += 1

    if guess > number:
        print("Lower your guess")
    elif number > guess:
        print("Increase your guess")
    elif number == guess:
        if attempts < 5:
            print(f"You are lucky! You guessed it in {attempts} attempts.")
        elif attempts < 10:
            print(f"Not bad. You guessed it in {attempts} attempts.")
        else:
            print(f"It took you {attempts} attempts to guess next time think smarter")
        break

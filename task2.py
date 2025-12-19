import random

print("This is Number Guessing Game")


number = random.randint(1, 100)

attempts = 0

while True:
    guess = int(input("Enter your guess (1-100): "))
    attempts += 1

    if guess < number:
        print("Too low! Try again.")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print("Awesome!!")
        print("You guessed the number in", attempts, "attempts.")
        break

import random

number = random.randint(1, 100)

while True:
    guess = int(input("Guess the number (1-100): "))

    if guess < number:
        print("Too Low")
    elif guess > number:
        print("Too High")
    else:
        print("Congratulations! You guessed correctly.")
        break

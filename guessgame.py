import random
number = random.randint(1, 100)
guess = 0
attempts = 0
while guess != number:
    guess = int(input("Enter the number"))
    attempts += 1
    if guess > number:
        print('guess again broo')
    elif guess < number:
        print("Too small, try again")
    else:
        print(f"finallyyyy u got the answer in {attempts} tries")


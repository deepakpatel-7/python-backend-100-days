import random

secret_number = random.randint(1,100)

attempts= 0

max_attempts = 7
won = False


print("Welcome to the Number Guessing Game!")
print("I have selected a number between 1 and 100.")
print(f"You have {max_attempts} attempts to guess it.")

while attempts < max_attempts :
    guess_input = input("Enter your guess").strip()

    if not guess_input.isdigit():
        print("Please enter a valid positive number.")
        continue

    guess = int(guess_input)

    if guess < 1 or guess > 100:
        print("Please enter a number between 1 and 100.")
        continue

    attempts += 1
    if guess == secret_number:
        print("Congratulations! You guessed correctly.")
        won = True
        break

    elif guess < secret_number:
        print("Too low! Try a higher number.")

    else:
        print("Too high! Try a lower number.")

    print(f"Attempts remaining: {max_attempts - attempts}")  

if won:
    print(f"You won in {attempts} attempts!")

else:
    print("Game over!")
    print(f"The correct number was {secret_number}.")  









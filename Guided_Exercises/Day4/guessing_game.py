secret_num = 7
attempts = 0
print("Welcome to the Number Guessing Game!")
while True:
    guess = int(input("Guess the number (1 to 10): "))
    attempts += 1
    if guess == secret_num:
        print("Congratulations! You guessed the correct number")
        print("Number of attempts:", attempts)
        break
    elif guess < secret_num:
        print("Your guess is too low. Try again!")
    else:
        print("Your guess is too high. Try again!")
        
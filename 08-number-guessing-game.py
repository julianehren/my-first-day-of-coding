import random

user_yes_no = input('Do you want to play a little game? Please answer with "Yes" or "No" behind this sentence. ')

if user_yes_no == "No":
    print("Okay, you are probably very busy. Maybe see you another day, bye!")

elif user_yes_no == "Yes":
    print("Okay, let's get started! This game is about guessing a secret number in as few tries as possible.")
    user_range = int(input("Now let's set your difficulty... How many numbers do you want the number range to include? "))
    secret_number = random.randint(1, user_range)
    print("Okay, now let's start guessing! Let's see how many tries it will take you to guess the secret number! ")
    guess = int(input("What is going to be your first guess? "))

    counter = 1

    while guess != secret_number:
        if guess < secret_number:
            guess = int(input("Almost! The secret number is bigger than " + str(guess) + ". Try again! "))
            counter = counter + 1
        elif guess > secret_number:
            guess = int(input("Almost! The secret number is smaller than " + str(guess) + ". Try again! "))
            counter = counter + 1
    print("Omg, you are a genius! The secret number is " + str(secret_number) + ", indeed!")
    print("You only needed to guess " + str(counter) + "x to figure it out. Good job!")

else:
    print('Omg, you are sooo bad. Get out of here! I do not even want to play with people who cannot even answer a simple "Yes" and "No" question. Bye!')

print("Thanks for playing!")




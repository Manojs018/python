import random
n = random . randint(1,10)
guess = 0

while guess != n:
    guess = int(input("Enter a number"))
    if guess < n:
        print("it is lesser")
    elif guess > n:
        print("it is larger")
    else:
        print("you got wright number")

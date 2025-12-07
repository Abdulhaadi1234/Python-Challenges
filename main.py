import random
import time
number=random.radinit(1, 100)
def intro():
    print("May I ask You for your name?")
    global name 
    name = input()
    print(name + ",we are going to play game. I am thinking of a number betweem 1 and 100")
    if(number%2==0):
        x='even'
    else:
        x='odd'
    print("\nThis is an {} number".format(x))
    time.sleep(.5)
    print("Go  ahead .Guess!")
def pick():
    guessesTaken = 0
    while guessesTaken < 6:
        time.sleep(.25)
        enter=input("Guess: ")
        try:
            guess = int(enter)
            if guess<=100 and guess>=1:
                guessesTaken=guessesTaken+1
                if guessesTaken<6:
                    if guess<number:
                        print("the guess of the number that you have entered is too low ")
                    if guess>number:
                        print("the guess of the number is too high")
                    if guess != number:
                        time.sleep(.5)
                        print("Try again!")
                    if guess == number:
                        break
            if guess>100 or guess<1:
                                p
import time 
import random
number=random.randint(1,67) #random number between 1-67
def intro():
    print("Welcome to the random Number Generator")
    global name #accssed by all the functions
    name=input("Enter your name:")
    #explain da game
    print(name+", we are a playing a game whereby I guess a number between 1-67 and u try to guess the number i have guessed")
    #check if odd or even
    if number%2==0:
        x='even'
    else:
        x='odd'
    #give a hint
    print("\n This is an {} number thats ur hint :D".format(x))
    time.sleep(0.9867)
    #ask the user for another guess
    print("Go ahead. Guess again")
#function to handle guessing
def pick():
    guessesTaken=0 #num of guesses
    while guessesTaken<17: #MAX OF 9 guesses
        time.sleep(0.267)
        enter=input()
        try:
            #converting the guess into an integer
            guess=int(enter)
            if guess>=1 and guess<=67:
                #inccrease the guess count
                guessesTaken+=1
                #check if guesses are available
                if guessesTaken<17:
                    #check if the num is smaller than the guessed number
                    if guess<number:
                        print("The Number is too low :( try guessing a bigger number")
                    if guess> number:
                        print("The number is too big/high try a smaller number")
                    if guess!=number:
                        time.sleep(0.267) 
                        print("Try again")
                    #if guess is correct.. somehow
                    if guess==number:
                        #stop the loop
                        break
            else:
                print("The number is not in the range that I guessed Try again")
                time.sleep(0.67)
                print("Please enter a number Between 1 and 67")
        except:
            #inout is not a number 
            print("please enter a number")
    if guess==number:
        guessesTaken=str(guessesTaken)
        print("Good job, {}:You guessed my number in {} guesses!! :D ".format(name,guessesTaken))
    #user failed to guess
    #and did a very bad job
    else:
        print("Nope,The number I was thinking of was"+str(number))
#replay
playagain="yes"
while playagain=="yes" or playagain=="yh" or playagain=="Yes" or playagain=="YES":
    intro()
    pick()
    print("Do you want to play again?")
    playagain=input()
    #thanks for playing...
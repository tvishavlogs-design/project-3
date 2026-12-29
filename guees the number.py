secret=27
attempts=5
won=False
print("WELCOME TO THE NUMBER GUESSING GAME !,U NEED TO GUESS THE NUMBER BETWEEN 1 TO 50")
while attempts > 0 and won == False:
    guess = int(input("enter your guess here(1 to 50):"))
    if guess == secret:
        won= True
    elif guess -secret <= 3 and secret- guess <=3:
        print("hot")
        attempts = attempts -1
    elif guess - secret <=8 and secret - guess <=8:
        print("warm")
        attempts= -1
    elif guess - secret<=15 and secret - guess <=15:
        print("cold")
        attempts= -1
    else:
        print("ice cold")
        attempts=attempts -1
    if won == False:
        for i in range(attempts):
            print("well done",end=" ")
    if won==True:
        print("YOU WIN !")
    else:
        print("OH NO,YOU LOSE,MY SECRET NUMBER WAS 27")
    



    

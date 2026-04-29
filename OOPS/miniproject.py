import random

target=random.randint(1,100)

while True:
    userchoice=int(input("guess the number"))
    if(userchoice==target):
        print("corrected guess")
        break

    elif(userchoice<target):
            print("your number is less than the target numbert")
    else:
        print("youe number is bigger than the target number")


    
print("game is over")
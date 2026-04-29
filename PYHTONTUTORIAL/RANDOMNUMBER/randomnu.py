import random

target=random.randint(1,100)

while True:
    userchoice=int(input("guess the number: "))
    if(userchoice==target):
        print("successfull guess the number")
        break
    
    elif(userchoice<target):
        print("your number is smaller than target number guess again")
    else:
        print("your number is bigger than target number guess again")

print("game over")
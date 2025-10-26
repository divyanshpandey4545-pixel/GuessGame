import random
randnum=random.randint(0,100)
turn=0
flag=0
while(True):
    turn+=1
    count=1
    guess=int(input("guess the number betwen 0 and 100 --> "))
    if(guess<randnum):
        print("your guess | too low try again")
        count+=1
        
    elif(guess>randnum):
        print("your guess | too high try again")
        count+=1
    else:
        print("you won")
        break
print(f"you guessed in {count} turns")
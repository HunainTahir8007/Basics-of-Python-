import random
choices=[-1,0,1]
selected=random.choice(choices)

print("-1  for SNAKE \n 0 for WATER \n 1 for GUN")
user=int(input("enter the number :: "))

if (user==-1 or selected==0):
    print("YOU WON ")
elif(user==-1 or selected==1):
    print("YOU LOSE")
elif(user==0 or selected==-1):
    print("YOU LOSE")
elif(user==0 or selected==1):
    print("YOU WON")
elif(user==1 or selected==-1):
    print("YOU WON ")
elif(user==1 or selected==0):
    print("YOU LOSE")
else:
    print("TIE")


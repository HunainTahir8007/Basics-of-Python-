x=int(input("please enter the first number :: "))
print(x)
if(x<0):
    print("the number you write is negative ")
elif(x>0):
    if(x<=10):
        print("the you enter is betwee nthe 1--10")
    elif(x>10 and x<=20):
        print("the number you enterd is between the 10 --20")
    else:
        print("the number is greater then the twenty ")
else:
    print("the number is zero  ")

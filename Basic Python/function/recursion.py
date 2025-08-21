#for the FACTORIAL
# def factorial(n):
#     if(n==0 or n==1):
#         return 1
#     else:
#         return n *factorial(n-1)

# num=int(input("enter the number :: "))
# print(factorial(num))

# for fabanocci series 

def fab(num):
    if(num==0):
        return 0
    elif(num==1):
        return 1
    else:
        return (fab(num-1)+fab(num-2))

print(fab(5))
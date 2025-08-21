a=int(input("enter the number "))
b=int(input("enter the second number "))

op=input("now enter the operator ")
if (op=="+"):
    print("the sum of the numbers is ",(a+b))
elif(op=="-"):
    print("the subtraction of the number is ",(a-b))
elif(op=="/"):
    print("the division of the numbers is : ",(a/b))
elif(op=="*"):
    print("the multiplication of the number is :",(a*b))
else:
    print("the remainder of the number is ",(a%b)) 
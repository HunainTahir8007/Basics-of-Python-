#match case statement is exactly equal to the switch  case in c++
x= int(input("please enter he number "))
match x:
    case 1:
        print("your number is one ")
    case 2:
        print("your number is two ")
    
    case 5:
        print("the number you write is five ")
    case _ if(x> 5 and x<10):
        print("the number is abve the five and below ten ")
    case _ if(x>10):
        print("the number is above the ten ")
        print("---------------------------------------------")

        a=int(input("please again enter thefirst number "))
        b=int(input("please enter the second number "))
        op=chr(input("enter the operator"))
        match op:
           case '+':
             print("THE SUM OF THE NUMBERS IS :: ",a+b)
           case '-':
                print("the subraction of the numbers is :: ",a-b)
           case '*':
                print("the  product of the numbers is :: ",a*b)
           case '/':
                print("the divison of the numbers is :: ",a/b)
           case _ :
                print("you enter the invalid opeator ")
            
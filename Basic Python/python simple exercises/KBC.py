questions=['which is the largest city of pakistan ?','how many provinces did pakistana have ?','which is the hottest city of pakistan ?','which city is the heart of pakistan ?' ,'which city of pakistan is most polluted ?']
answers=['Karachi','4','Sibi','Islamabad ','Lahore']

balance=0
for i in range(len(questions)):
    print(questions[i])
    cadans=input("enter the answer ")
    if(answers[i]==cadans):
        print("Congratulations you WON ")
        balance=balance+1000
        print("your new balance is ", balance)
    elif(answers[i]!=cadans):
        print("Incorrect Answer ")
        print("You lost")
print("Total Winnings ", balance )
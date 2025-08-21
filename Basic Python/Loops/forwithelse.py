for i in range(10):
    print(i+1)
    if(i==7):
        break    #if we braeak it the else cannot be executed 
else:
    print('yes we are in else statement ')  # else executed after the all iterations of the the loop

print("out of loop")

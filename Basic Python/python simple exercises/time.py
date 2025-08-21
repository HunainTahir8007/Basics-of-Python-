import time
t=time.strftime('%H:%M:%S')
print(t)
hour=int(time.strftime("%H"))

if(hour>0 and hour<=12):
    print("good morning sir")
elif(hour>12 and hour<=17):
    print("good afternoon sir")
elif(hour>17 and hour<=20):
    print("good evening sir")
else:
    print("good night sir ")
tup=(1,2,34,5,6,"hello",5.5)
# tup(1)   it is not tuple but it is int
# tup(1,)   now it is tuple 
print(tup)
print(tup[0:3])
print(tup[0:6:2])
print(tup[5])
tup2=tup[0:3]
print(tup2)

if "hello" in tup:
    print('Yes')
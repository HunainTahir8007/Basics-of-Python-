#  a tuple canot be changed if want to change it firstly we have to convert 
#it into the list so can easily spply operations on it 
# last then again change it into the tuple 
# tup=(1,2,3,4,5,6,"harry")
# res=list(tup)
# res.append(3)
# res.insert(3,2)
# print(res)
# tup=tuple(res)
# print(tup) 

tup=(1,2,3,4,5,6,6,67,66,6,6,7,8,9)
print(tup.count(6))
print(tup.index(6,7,11))
def val(x):
    return lambda y: y*x
 
z=val(5)  # first we pass val to function then it is equal to another val then we give val to the another datatype
 
print(z(2))

def myfunc(n):
  return lambda a : a * n

mydoubler = myfunc(2)
mytripler = myfunc(3)

print(mydoubler(11))
print(mytripler(11))
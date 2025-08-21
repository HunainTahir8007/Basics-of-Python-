from functools import reduce

l=[10,20,30,40,50,60,70,80,90]

red=reduce(lambda a,b:a+b,l)
print(red)

from functools import reduce

nums = [1, 5, 3, 9, 2]

maximum = reduce(lambda a, b: a if a > b else b, nums)
print(maximum)  # Output: 9

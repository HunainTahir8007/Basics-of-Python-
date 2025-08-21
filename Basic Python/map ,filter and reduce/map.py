l =[1,2,3,4,5,6,7,8]

new=list(map(lambda x:x*x*x,l))  # map can take  one fun and one iterable  (returns the applied function on all list members

print(new)

a = [1, 2, 3]
b = [4, 5, 6]

result = list(map(lambda x, y: x + y, a, b))

print((result))

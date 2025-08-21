l=[1,2,3,4,5,6,78]

fil=list(filter(lambda a:a>4, l)) # it returns true when val is greater then 4
print(fil)

names = ["Ali", "Hunain", "Zia", "Ahmed"]
filtered_names = filter(lambda name: len(name) > 3, names)
print(list(filtered_names))  # Output: ['Hunain', 'Ahmed']

# dic={"name":'Hunain','age':18,'city': 'Mailsi'}
# print(dic.keys())
# print(dic.values())

info = {'name':'Karan', 'age':19, 'eligible':True}

# for key in info.keys():
#    print(f"The value corresponding to the key {key} is {info[key]}")

print(info.items())
for key, value in info.items():
  print(f"The value corresponding to the key {key} is {value}") 
  
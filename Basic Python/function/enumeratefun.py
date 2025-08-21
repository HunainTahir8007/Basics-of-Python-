marks=[1,23,45,95,50]
# index=0
# for mark in marks:
#     print(mark)
#     if index==3:
#         print("hunain you are good ")
#     index+=1
                          #to overcome we use enumerate function

# for index,mark in enumerate(marks):
#     print(mark)
#     if index==3:
#         print("you are good ")

# fruits = ['apple', 'banana', 'mango']
 

languages = ['Python', 'Java', 'C++', 'JavaScript']

for i, lang in enumerate(languages):
    if i % 2 == 0:  # skip odd-indexed items
        print(f"{i}: {lang}")

#string are immutable (string cannot be changed but can bhwe
# writtted in upper as well as in the lower letters )
name="Abdullah"
print(name.upper())
print(name.lower())
name2="!!!harry!!!! !!!harry !!!!"
#rstrip can remove the tail symbols like the ! @ # 
print(name2.rstrip("!"))
#replace replaces the string with the other string 
print(name2.replace("harry",  "john"))
#split  where there are spaces then this fuction will split the string in the list 
print(name2.split(" "))
#capitalize can capital the first letter of the string 
x="hellototheworld!!!"
print(x.capitalize())
#center with add the blank spaces as your requiremnet 
print(x.center(60))
#count the specific thing in the string 
print(name2.count("harry"))
print(name2.count("!"))
#endswith 
print(x.endswith("!!!"))
print(x.endswith("*!!"))
print(x.endswith("to",1,8))
#find()
print(x.find("to"))
#isalnum()
print(x.isalnum())
y="hellototheworld"
print(y.isalpha())


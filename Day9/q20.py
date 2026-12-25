#Q20.From a list of strings, use filter() to select strings 
# longer than 3 characters, then use map() to convert them
#to lowercase.

name = ["Om","Ram","Sham","Manthan","Raj"]
filtered = list(filter(lambda n : len(n)>3,name))
result = list(map(str.lower,filtered))
print(result)
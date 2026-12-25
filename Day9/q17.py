#Q17.
#Given a list of strings, use filter() to remove empty strings

name = ["Om","Ram","Sham","Manthan",""]
result = list(filter(lambda n : n !="",name))
print(result)
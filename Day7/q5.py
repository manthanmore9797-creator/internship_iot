#Q5.Use map() to find the length of each string in a list of names

Names = ["Ram", "Sham", "Rahul", "Manthan"]
name_length = list(map(len,Names))

print(f"Name of list : = {Names}")
print(f"Names_length = {name_length}")
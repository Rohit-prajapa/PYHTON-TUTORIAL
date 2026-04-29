# a = int(input("enter the 1st number: "))
# b = int(input("enter the 2nd number: "))
# c = int(input("enter the 3rd number: "))

marks = {}   # better variable name

marks.update({"math": 90})
marks.update({"chem": 80})
marks.update({"phy": 87})

print(list(marks.values()))  # prints all values

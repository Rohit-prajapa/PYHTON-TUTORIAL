student={ 
    "name": "rohit prajapati",
    "subject":{ 
        "phy":90,
        "math":94,
        "chem":98
    }
}
# print(student)
# print(student["subject"]["chem"])

print(list(student.keys())) 
print(list(student["subject"].keys()))

# print(len(student.keys()))
# print(list(student.values()))
# print(list(student.items()))
# pairs=list(student.items())
# print(pairs[0])

# print(student["name"])
# print(student.get("name"))

student.update({"city":"varanasi"})
print(student)
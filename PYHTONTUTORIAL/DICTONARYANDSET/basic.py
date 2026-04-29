info={ 
    "name": "rohit prajapati",
    "CGPA": 9.7,
    "marks" : 98.4,
    "subjetc": ["c","cpp","java"],
    "topics" : ("dict","set")
}
# print(info)
# print(type(info))

# print(info["CGPA"])
# print(info["name"])
# print(info["marks"])
# print(info["subjetc"])
# print(info["topics"])

# info["name"]="mohit"
# info["surname"]="prajapati"
# print(info)

# info["CGPA"]=9.9
# print(info)


null_dict={}
null_dict["name"]="rohit prajapati"
print(null_dict)


student={ 
    "name": "rohit prajapati",
    "subject":{ 
        "phy":90,
        "math":94,
        "chem":98
    }
}
print(student)

print(student["subject"]["math"])
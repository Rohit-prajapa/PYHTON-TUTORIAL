# f=open("demo.txt","r")
# data=f.read(8)
# print(data)
# print(type(data))
# f.close()
#read line by  line
# f=open("demo.txt","r")
# line1=f.readline()
# print(line1)

# line2=f.readline()
# print(line2)

# line3=f.readline()
# print(line3)

# print(type(line2))

#write in file


# f=open("demo.txt","w")
# f.write("i want to learn javascript from college wallah")

# f.close()

#append new data in file

# f=open("demo.txt","a")
# f.write("then i learn reactjs")

# f.close()

#r+ overwriteing
# f=open("demo.txt","r+")
# f.write("abc")
# print(f.read())
# f.close()

#with key word

# with open("demo.txt","r") as f:
#  data=f.read()
#  print(data)

# with open("demo.txt","w") as f:
#  f.write("my name is rohit prajapati")

import os
os.remove("sample.txt")

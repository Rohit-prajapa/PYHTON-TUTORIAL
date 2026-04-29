# f=open("prectics.txt","r")
# data=f.read()
# print(data)
# print(type(data))
# with open("prectics.txt","r") as f:
#     f.write("hii everyone\nwe are learning file I/O\n")
#     f.write("using java\n i like programming in java ")
#     data=f.read()

# new_data = data.replace("java","pyhton")
# print(new_data)

# with open("prectics.txt","w") as f:
#     f.write(new_data)
# def check_for_word():
#    word="learning"
#    with open("prectics.txt","r") as f:
#      data=f.read()
#      if(data.find(word)!=-1):
#         print("found")
#      else:
#          print("not found")
 
# check_for_word()

# def check_for_line():
#    word="programming"
#    data=True
#    line_no=1
#    with open("prectics.txt","r") as f:
#       while data:
#          data=f.readline()
#          if(word in data):
#           print(line_no)
#          line_no=line_no+1

#    return -1


# check_for_line() 
count=0
with open("prectics.txt","r") as f:
    data=f.read()
    print(data)
    # num=""
    # for i in range(len(data)):
    #     if(data[i]==","):
    #         print(num)
    #         num=""
    #     else:
    #         num+=data[i]
    num=data.split(",")
    print(num)
    for val in num:
        if(int(val)%2==0):
            count+=1
print(count)

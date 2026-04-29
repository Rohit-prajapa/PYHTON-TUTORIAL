# # f=open(r"C:\Users\Rohit Prajapati\python tutorial\PYHTONTUTORIAL\FILE\demo.txt","w")
# # f.write("i am learning javascript from pw")

# # f=open(r"C:\Users\Rohit Prajapati\python tutorial\PYHTONTUTORIAL\FILE\demo.txt","a")
# # f.write("i am learning javascript from pw than i move to react js")
# # f.close()

# f=open(r"C:\Users\Rohit Prajapati\python tutorial\PYHTONTUTORIAL\FILE\demo.txt","w+")
# data=f.read()
# print(data)
# f.write("i am 20 year old")
# f.close()

with open(r"C:\Users\Rohit Prajapati\python tutorial\PYHTONTUTORIAL\FILE\demo.txt","r") as f:
    data=f.read()
    print(data)

with open(r"C:\Users\Rohit Prajapati\python tutorial\PYHTONTUTORIAL\FILE\demo.txt","w") as f:
    f.write("my name is rohit prajapati")
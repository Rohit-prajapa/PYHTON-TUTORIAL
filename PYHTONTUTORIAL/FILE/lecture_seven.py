
f = open(r"C:\Users\Rohit Prajapati\python tutorial\PYHTONTUTORIAL\FILE\demo.txt", "r")

data = f.read() 
print(data) 

line1=f.readline()
print(line1)

line2=f.readline()
print(line2)
print(type(data))
f.close()



f=open(r"C:\Users\Rohit Prajapati\python tutorial\PYHTONTUTORIAL\FILE\prectics.txt","r")
data=f.read()
new_data=data.replace("java","python")
print(new_data)

f=open(r"C:\Users\Rohit Prajapati\python tutorial\PYHTONTUTORIAL\FILE\prectics.txt","w")
f.write(new_data)
f.close()
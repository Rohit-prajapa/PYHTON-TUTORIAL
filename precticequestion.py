A=int(input("enter the number"))
G=input("enter male/female")
if((A==1 or A==2) and G=="male"):
    print("fee is 100")
elif(A==1 or A==2 or G=="female"):
    print("fee is 200")
elif(A==5 and G=="male"):
    print("fee is 300")
else:
    print("no fee")

#recursive function
n=int(input("enter the number"))
def show(n):
    if(n==0):
        return
    print(n)
    show(n-1)

show(n)
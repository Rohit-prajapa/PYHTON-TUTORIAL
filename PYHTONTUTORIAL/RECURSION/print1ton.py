n=int(input("enter the number"))

def print_nto1(n):
    if(n==0):
        return
    print_nto1(n-1)
    print(n)
   

print_nto1(n)
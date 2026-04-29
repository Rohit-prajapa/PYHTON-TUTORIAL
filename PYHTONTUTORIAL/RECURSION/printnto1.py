n=int(input("enter the number"))

def print_nto1(n):
    if(n==0):
        return
    print(n)
    print_nto1(n-1)

print_nto1(n)
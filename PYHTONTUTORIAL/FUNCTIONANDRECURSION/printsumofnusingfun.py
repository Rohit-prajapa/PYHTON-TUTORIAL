n=int(input("enter the number: "))

def sum(n):
    sum=0
    for i in range(1,n+1):
        sum=sum+i
    return sum

c=sum(n)
print("the sum of the given number is :",c)
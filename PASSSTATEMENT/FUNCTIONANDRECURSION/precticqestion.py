# a=["rohit","mothi","rahul","satyam"]
# # print(len(a))
# print(a)
n=int(input("enter the number"))

def fact(n):
    if(n==0 or n==1):
        return 1
    return n*fact(n-1)
s=fact(n)
print(s)
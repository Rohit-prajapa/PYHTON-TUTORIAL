list1=[1,2,3,2,1]
print(list1)

list2=list1.copy()
list2.reverse()

if(list2==list1):
    print("it is a palindrome")
else:
    print("it is  not  a palindrome")
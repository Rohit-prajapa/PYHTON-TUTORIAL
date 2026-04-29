# print("Hello, World!")

#add two number
# a=5
# b=10
# print(a+b)

#input from user

# name=input("enter the name")
# print(name)


#even odd 

# n=int(input("enter the number"))
# if(n%2==0):
#     print("even number")
# else:
#     print("odd number")

#factorial

# n=int(input("enter the number"))
# fact=1

# for i in range(1,n+1):
#     fact=fact*i

# print(fact)

#fibbo series

# n=int(input("enter the number"))
# a,b=1,1
# for i  in range(n):
#     print(a, end=" ")
#     a,b=b,a+b

#largest of three
# a=int(input("enter the 1st number"))
# b=int(input("enter the 2nd number"))
# c=int(input("enter the 3rd number")) 
# if(a>=b and a>=c):
#     print(a,"is greater number")
# elif(b>=a and b>=c):
#     print(b,"is greater number")
# else:
#     print(c,"is greater number")

#2nd method

# a,b,c=10,20,30
# print(max(a,b,c))

#sumof list
# list=[2,3,4,5]
# print(sum(list))
# print(len(list))

#reverse a string
# n=input("enter the string")
# print(n[::-1])

#palindrome check
# s=input("enter the string")
# print("palindrome") if(s == s[::-1]) else print("not palindrome")

# s = input("enter the string: ")
# print("palindrome") if (s == s[::-1]) else print("not palindrome")

#prime number check

# n=int(input("enter the number"))
# flag=True
# for i in range(2,n):
#     if(n%i==0):
#         flag=False
#         break

# if(flag==True):
#         print("prime number")
# else:
#         print("not prime number")

#prime number check

# n=int(input("enter the number"))
# flag=True
# for i in range(2,n):
#     if(n%i==0):
#         flag=False
#         break

# if(flag==True):
#     print("prime number")
# else:
#     print("not a prime number")


#print 1 to n
# n=int(input("enter the number"))
# for i in range(1,n+1,1):
#     print(i)

#swap two number
# a=int(input("enter the 1st number"))
# b=int(input("enter the 2nd number"))
# print(a,b)
# temp=a
# a=b
# b=temp
# print(a,b)

#swap 2nd method
# a=int(input("enter the 1st number"))
# b=int(input("enter the 2nd number"))
# print(a,b)
# a=a+b
# b=a-b
# a=a-b
# print(a,b)

#area os circle
# radius=float(input("enter the radius"))
# area=3.14*radius*radius
# print(area)

#volume of sphere
# radius=float(input("enter the radius"))
# volume=4/3*radius*radius*radius
# print(volume)

#string to uppercase
# s=input("enter the string: ")
# # print(s.upper())
# print(s.lower())

#count number of vowel
# s=input("enter the string:")
# count=0
# vowel="aeiouAEIOU"

# for ch in s:
#     if(ch in vowel):
#         count+=1

# print("number of vowel is:",count)





#count no of vowel
# s=input("enter the string: ")
# count=0
# vowel="aeiouAEIOU"

# for ch in s:
#     if(ch in vowel):
#         count=count+1

# print("number of vowel is : ",count)

#table of number n
# n=int(input("enter the number"))
# for i in range(1,11,1):
#     print(n*i)

#sum of digit
# n=int(input("enter the digit: "))
# sum=0
# while n>0:
#     ld=n%10
#     n=n//10
#     sum=sum+ld

# print("the sum of the given digit is : ",sum)

#multiplication of n
# n=int(input("enter the digit: "))
# product=1
# while n>0:
#     ld=n%10
#     n=n//10
#     product=product*ld

# print("the product of the given digit is : ",product)

#reverse the number

# n=int(input("enter the digit: "))
# rev=0
# while n>0:
#     ld=n%10
#     rev=rev*10+ld
#     n=n//10

# print("the rev of the given digit is : ",rev)

#reverse 2 
# n = int(input("enter the digit: "))
# rev = int(str(n)[::-1])
# print(rev)

#second largest 
# list=[10,20,50,40]
# print(sorted(list)[-2])

#simple calculator

# a=int(input("enter the 1st number"))
# b=int(input("enter the 2nd number"))
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)

#remove duplicate
# lst=[1,2,2,2,3,4,5]
# print(list(set(lst)))

#check positive negative
# n=int(input("enter the number: "))
# if(n>=0):
#     print("it is  a postive number")
# else:
#     print("it is negative number")


# s=input("enter the string:")
# print(len(s))

#odd number 1 to 100
# n=int(input("enter the number"))
# for i in range(1,n+1,2):
#     print(i)

#even number 1 to 100

# n=int(input("enter the number"))
# for i in range(2,n+1,2):
#     print(i)

#Multiply Numbers in List
# lst=[1,2,3,4]
# product=1
# for i in lst:
#     product=product*i

# print(product)

#simple interest
# p=float(input("enter the principal value :"))
# r=float(input("enter the rate :"))
# t=float(input("enter the time: "))

# si=(p*r*t)/100
# print("the simple interst is : ",si)

#compound interest
# p=float(input("enter the principal value :"))
# r=float(input("enter the rate :"))
# t=float(input("enter the time: "))

# ci=p*(1+r/100)**t
# print("the simple interst is : ",ci)

#pattern printing
# for i in range(5):
#     print("*"* (i+1))

#reverse star printing
# for i in range(5,0,-1):
#     print("*"*i)

# list=[10,20,40,39,57,87]
# print(max(list))
# print(min(list))

# n=int(input("enter the year"))
# if((n%4==0 and n%100!=0)or (n%400==0)):
#     print("it is leap year")
# else:
#     print("it is not a leap year")

# import random
# print(random.randint(1,100))


#cel to fore
# c=float(input("enter the celsius in degree "))
# print((c*9/5)+32)

#Convert Fahrenheit to Celsius
# f=float(input("enter the fahrenheit:"))
# print((f-32)*5/9)

# ch=input("enter the alphabet: ")
# if(ch.isalpha()):
#     print("alphabet")
# else:
#     print("not alphabet")

#list sorting
# list=[1,3,2,6,5,9,7,10,11,6,19,15]
# list.sort()
# print(list)

# dict={ 
#     "name":"rohit prajapati",
#     "age":20
# }
# print(dict["name"])
# print(dict["age"])
# print(dict)

#square of number
# list=[1,2,3,4,5]
# for i in list:
#     print(i*i)

# n=int(input("enter the number:"))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i

# print(sum)

# list=[1,2,3,4]
# print(tuple(list))


def hello():
    print("hello world")

hello()



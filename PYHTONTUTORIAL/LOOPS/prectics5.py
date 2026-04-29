nums=[1,4,9,16,25,36,49,64,81,100]

x=int(input("enter the number to search"))
i=0
bool=False
while(i<len(nums)):
    print(nums[i])
    if(nums[i]==x):
      bool=True
    i=i+1
    if(bool==True):
        print("number is found")
    else:
        print("number is not found")
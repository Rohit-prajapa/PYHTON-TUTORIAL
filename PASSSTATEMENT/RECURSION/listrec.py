number=[10,20,30,40,50]
def print_list(list,index=0):
    if(index==len(list)):
       return
    print(list[index])
    print_list(list,index+1)
print_list(number)
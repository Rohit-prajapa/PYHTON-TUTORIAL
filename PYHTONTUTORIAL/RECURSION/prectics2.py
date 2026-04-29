nums=[10,20,30,40,50]

def print_el(nums, idx=0):
    if(idx==len(nums)):
        return
    print(nums[idx])
    print_el(nums,idx+1)

print_el(nums)
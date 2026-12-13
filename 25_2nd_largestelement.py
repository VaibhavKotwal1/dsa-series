nums=[55,98,56,76,36,78,]
largest=float("-inf")
Second_largest=float("-infinity")
for i in range(0,len(nums)):
    if nums[i]>largest:
        Second_largest=largest
        largest=nums[i]
    elif nums[i]> Second_largest and nums[i]!=largest:
        Second_largest=nums[i]
print(Second_largest)        





nums=[55,32,45,69,-78,92]

largest=nums[0]
n=len(nums)
for i in range(0,n):
    largest=max(largest,nums[i])
print(largest)        
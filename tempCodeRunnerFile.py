nums=[3,5,6,9,4,8,7,2,10]

def reverse(nums,left,right):
    while left<right:
        nums[left],nums[right]=nums[right],nums[left]
        left  +=1
        right -=1
reverse (n-k,n-1)
reverse (0,n-k,-1)
reverse (0,n-1)
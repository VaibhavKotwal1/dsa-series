# nums=[3,5,6,9,4,8,7,2,10]

# def reverse(nums,left,right):
#     while left<right:
#         nums[left],nums[right]=nums[right],nums[left]
#         left  +=1
#         right -=1
# reverse (n-k,n-1)
# reverse (0,n-k,-1)
# reverse (0,n-1)
nums = [3, 5, 6, 9, 4, 8, 7, 2, 10]
k = 3

def reverse(nums, left, right):
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

n = len(nums)
k %= n

if n > 1 and k > 0:
    reverse(nums, 0, n - 1)
    reverse(nums, 0, k - 1)
    reverse(nums, k, n - 1)

print(nums)
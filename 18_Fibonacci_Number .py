class Solution:
    def func(self, num):
        if num == 0 or num == 1:
            return num
        return self.func(num - 1) + self.func(num - 2)


s = Solution()
print(s.func(6))  # 8
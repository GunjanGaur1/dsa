class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)+1
        seen=set(nums)
        for i in range(0,n):
            if i not in seen:
                return i
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        n = len(nums)
        count=0
        maxcount=float('-inf')
        for i in range(n):
            if nums[i]==1:
                count=count+1
            else:
                count=0
            maxcount=max(count,maxcount)
        return maxcount

         
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        n = len(nums)
        count=0
        maxcount=-1
        for i in range(n):
            if nums[i]==1:
                count=count+1
                maxcount=max(count,maxcount)
            else:
                count=0
            maxcount=max(maxcount,count)
        return maxcount
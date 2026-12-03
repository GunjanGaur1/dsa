class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        ssum=0
        maxsum=nums[0]
        for i in range(n):
            ssum = ssum + nums[i]
            maxsum=max(maxsum,ssum)
            if ssum<0:
                ssum=0
        return maxsum
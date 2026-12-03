class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        ssum = 0
        maxisum = nums[0]
        for i in range(n):
            ssum = ssum + nums[i]
            maxisum = max(maxisum,ssum)

            if ssum<0:
                ssum = 0
        
        return maxisum
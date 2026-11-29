class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        ssum = 0
        ans = float('-inf')
        for i in range(n):
            ssum = ssum + nums[i]
            if ssum<0:
                ssum = 0
            ans=max(ssum,ans)
            

        return ans
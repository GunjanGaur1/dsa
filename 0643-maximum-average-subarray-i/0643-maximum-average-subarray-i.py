class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        n = len(nums)
        l=0
        r=0
        ssum = 0
        c = 0
        maxisum = float('-inf')
        while(r<n):
            ssum = ssum+nums[r]
            c=c+1
            if c>k:
                ssum = ssum-nums[l]
                l=l+1
                c=c-1
            if c==k:
                maxisum = max(ssum/k,maxisum)
            r += 1
        return maxisum

                





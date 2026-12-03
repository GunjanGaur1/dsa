class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        n = len(nums)
        k=0
        ans=[0]*n
        for i in range(n):
            if nums[i]>0:
                ans[k]=nums[i]
                k=k+2
        l=1
        for i in range(n):
            if nums[i]<0:
                ans[l]=nums[i]
                l=l+2
        
        return ans

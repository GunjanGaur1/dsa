class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        n=len(nums)
        k=0
        for i in range(n):
            if nums[i]!=0:
                nums[k]=nums[i]
                k=k+1
        for i in range(k,n):
            nums[i]=0

        
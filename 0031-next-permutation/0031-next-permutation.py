class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        n = len(nums)
        #n=2, loops 0,1,2

        index = -1

        for i in range(n-2,-1,-1):
            if nums[i]<nums[i+1]:
                index=i
                break
        
        if index==-1:
            nums.reverse()
            return ##stop executing we did what was needed
        
        for i in range(n-1,index,-1):
            if nums[i]>nums[index]:
                nums[i],nums[index]=nums[index],nums[i]
                break

        left = index+1
        right= n-1

        while left<right:
            nums[left],nums[right]=nums[right],nums[left]
            left=left+1
            right=right-1


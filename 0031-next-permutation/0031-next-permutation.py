class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        n = len(nums)
        index=-1
        maxi = float('inf')
        indexi=-1
        for i in range(n-2,-1,-1):
            if nums[i]<nums[i+1]:
                index = i 
                break
        print(index)

        if index==-1:
            return nums.reverse()
        else:
            for i in range(index+1,n):
                if nums[i]>nums[index]:
                    maxi=nums[i]
                    indexi=i
        print(indexi)
        nums[index],nums[indexi]=nums[indexi],nums[index]
        nums[index+1:] = nums[index+1:][::-1]
        
        return nums

        
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n=len(nums)
        nums.sort()
        ans=[]

        for i in range(n):
            if i>0 and nums[i]==nums[i-1]:
                continue
            low=i+1
            high = n-1

            while low<high:
                if nums[i]+nums[low]+nums[high]==0:
                    ans.append([nums[i],nums[low],nums[high]])
                    low=low+1
                    high=high-1
                    while low<high and nums[low]==nums[low-1]:
                        low=low+1
                    while low<high and nums[high]==nums[high+1]:
                        high=high-1
                elif nums[i]+nums[low]+nums[high]>0:
                    high=high-1
                else:
                    low=low+1
            
        return ans
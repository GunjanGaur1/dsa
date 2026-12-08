class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        ele=0
        count=0

        for i in range(n):
            if count==0:
                ele=nums[i]
                count=1
            elif nums[i]==ele:
                count=count+1
            else:
                count=count-1
        print(count)
        print(ele)  
        
        return ele



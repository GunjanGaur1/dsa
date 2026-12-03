class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        hash={}
        for i in range(n):
            if nums[i] not in hash:
                hash[nums[i]]= 1
            else:
                hash[nums[i]]=hash[nums[i]]+1
        
        for key,value in hash.items():
            if value>n/2:
                return key


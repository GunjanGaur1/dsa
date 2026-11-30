class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        n = len(nums)
        hash={}
        result=[]

        for i in range(n):
            if nums[i] not in hash:
                hash[nums[i]]=1
            else:
                hash[nums[i]]=hash[nums[i]]+1
        
        for key, value in hash.items():
            if value > n // 3:
                result.append(key)

        return result
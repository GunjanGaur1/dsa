class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        hash={}
        for i in range(n):
            if target-nums[i] in hash:
                return hash[target-nums[i]],i
            hash[nums[i]] = i
            
                
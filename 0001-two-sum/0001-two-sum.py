class Solution(object):
    def twoSum(self, nums, target):
        hash = {}
        n = len(nums)
        hash = {}
        for i in range(n):
            if target-nums[i] in hash:
                return hash[target-nums[i]],i
            
            hash[nums[i]]=i

        
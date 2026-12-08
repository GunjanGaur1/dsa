class Solution(object):
    def twoSum(self, nums, target):
        hashmap = {}
        n=len(nums)
        for i in range(n):
            if target-nums[i] in hashmap:
                return [hashmap[target-nums[i]],i]
            hashmap[nums[i]]=i


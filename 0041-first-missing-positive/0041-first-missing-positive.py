class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        seen = set(nums)
        n = len(nums)
        for i in range(1,n+2):
            if i not in seen:
                return i
            
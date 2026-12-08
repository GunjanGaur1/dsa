class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        n = len(nums)
        arr=[0] * (2*n)
        for i in range(n):
            arr[i]=nums[i]
        for i in range(n,2*n):
            arr[i] = nums[i-n]
        return arr
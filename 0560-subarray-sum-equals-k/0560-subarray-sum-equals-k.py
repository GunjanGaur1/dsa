class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        c=0
        n=len(nums)
        hash={0:1}
        current_sum = 0
        for i in range(n):
            current_sum += nums[i]
            print(current_sum)
            if current_sum-k in hash:
                c=c+hash[current_sum-k]
            hash[current_sum] = hash.get(current_sum, 0) + 1
        return c
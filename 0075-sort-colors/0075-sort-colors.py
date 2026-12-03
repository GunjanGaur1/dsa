class Solution:
    def sortColors(self, nums: list[int]) -> None:
        n=len(nums)
        low=0
        mid = 0
        high = n-1

        while mid<=high:
            if nums[mid]==1:
                mid=mid+1
            elif nums[mid]==0:
                nums[mid],nums[low]=nums[low],nums[mid]
                mid=mid+1
                low=low+1
            else:
                nums[mid],nums[high]=nums[high],nums[mid]
                high=high-1

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        n = len(nums)
        mid = 0
        low=mid
        high=n-1

        while mid<=high:
            if nums[mid]==0:
                nums[low],nums[mid]=nums[mid],nums[low]
                mid=mid+1
                low=low+1
            elif nums[mid]==1:
                mid=mid+1 
            else:
                nums[mid],nums[high]=nums[high],nums[mid]
                high=high-1
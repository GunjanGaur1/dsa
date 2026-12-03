class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        
        n = len(nums)
        k = k%n
        low=0
        high=n-1

        def swap(low,high):
            
            while(low<high):
                nums[low],nums[high]=nums[high],nums[low]
                low=low+1
                high=high-1

        swap(0,n-1)
        swap(0,k-1)
        swap(k,n-1)

        
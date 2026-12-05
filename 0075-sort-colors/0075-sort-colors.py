class Solution:
    def sortColors(self, nums: list[int]) -> None:
        n = len(nums)
        count=0
        count1=0
        count2=0

        for i in range(n):
            if nums[i]==0:
                count=count+1
            elif nums[i]==1:
                count1=count1+1
            elif nums[i]==2:
                count2=count2+1
        print(count)
        print(count1)
        print(count2)

        for i in range(0,count):
            nums[i]=0
        for i in range(count,count+count1):
            nums[i]=1
        for i in range(count+count1,len(nums)):
            nums[i]=2
        
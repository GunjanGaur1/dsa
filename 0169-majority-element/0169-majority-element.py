class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        ele1=0
        ele2=0
        c1=0
        c2=0

        for i in range(n):
            if c1==0 and nums[i]!=ele2:
                ele1=nums[i]
                c1=1
            elif c2==0 and nums[i]!=ele1:
                ele2=nums[i]
                c2=1
            elif nums[i]==ele1:
                c1=c1+1
            elif nums[i]==ele2:
                c2=c2+1
            else:
                c1=c1-1
                c2=c2-1
        print(ele1)
        print(ele2)

        result = []
        count=0
        count1=0

        for i in range(n):
            if nums[i]==ele1:
                count=count+1
            elif nums[i]==ele2:
                count1=count1+1
        print(count)
        print(count1)

        if count>n/2:
            return ele1
        if count1>n/2:
            return ele2
        
            
        


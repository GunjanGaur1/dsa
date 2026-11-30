class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        c1=0
        c2=0
        ele1=0
        ele2=0
        n=len(nums)

        for i in range(n):
            if c1==0 and nums[i]!=ele2:
                c1=1
                ele1=nums[i]
            elif c2==0 and nums[i]!=ele1:
                c2=1
                ele2=nums[i]
            elif nums[i]==ele1:
                c1=c1+1
            elif nums[i]==ele2:
                c2=c2+1
            else:
                c1=c1-1
                c2=c2-1
        
    
        c1 = 0
        c2 = 0

        for num in nums:
            if num == ele1:
                c1 += 1
            elif num == ele2:
                c2 += 1
        
        result = []

        if c1 > n // 3:
            result.append(ele1)

        if c2 > n // 3:
            result.append(ele2)

        return result


        

            
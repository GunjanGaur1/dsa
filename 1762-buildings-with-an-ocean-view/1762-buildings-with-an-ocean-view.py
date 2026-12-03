class Solution:
    def findBuildings(self, heights: list[int]) -> list[int]:
        n = len(heights)
        ans = []

        ans.append(n-1)
        max=heights[n-1]
        for i in range(n-1,-1,-1):
            if heights[i]>max:
                ans.append(i)
                
                max=heights[i]
        
        return sorted(ans)
            

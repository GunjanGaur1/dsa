class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        numRows = rowIndex+1
        ans = [[1]]
        prev = [1]
        for i in range(numRows):
            row=[1]
            for j in range(len(prev)-1):
                value = prev[j]+prev[j+1]
                row.append(value)
            row.append(1)
            ans.append(row)
            prev = row
        
        return ans[rowIndex]

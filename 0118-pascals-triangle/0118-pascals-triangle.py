class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        ans = [[1]]
        prev = [1]

        for i in range(numRows-1):
            row=[1]
            for j in range(len(prev)-1):
                value = prev[j]+prev[j+1]
                row.append(value)
            row.append(1)
            print("row",row)
            ans.append(row)
            print("ans",ans)
            prev=row
        return ans

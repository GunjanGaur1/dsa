class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        res=[]
        if numRows==1:
            return[[1]]
        if numRows==2:
            return[[1],[1,1]]
        res=[[1],[1,1]]
        for i in range(numRows-2):
            prev=res[-1]
            curr=[1]
            for i in range(len(prev)-1):
                curr.append(prev[i]+prev[i+1])
            curr.append(1)
            res.append(curr)
            print(res)

        return res



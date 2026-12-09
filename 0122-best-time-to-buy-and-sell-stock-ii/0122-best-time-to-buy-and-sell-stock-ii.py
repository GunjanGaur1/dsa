class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        mini=prices[0]
        profit=0
        maxiprofit=0
        for i in range(1,n):
            if prices[i]>prices[i-1]:
                profit=profit+(prices[i]-prices[i-1])
        return profit

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        leastPrice = prices[0]
        maxProfit = 0
        for idx in range(1,len(prices)):
            leastPrice=min(leastPrice,prices[idx])
            currentProfit=prices[idx] - leastPrice
            maxProfit=max(maxProfit,currentProfit)
        return maxProfit
        #O(n)-time complexity
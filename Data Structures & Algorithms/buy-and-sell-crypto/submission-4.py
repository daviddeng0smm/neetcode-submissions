class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = l + 1
        maxProfit = 0
        
        while r < len(prices):
            if prices[r] >= prices[l]:
                if prices[r] - prices[l] > maxProfit:
                    maxProfit = prices[r] - prices[l]
                r+=1
            elif prices[r] < prices[l]:
                l = r
                r+=1
        return maxProfit
            
            
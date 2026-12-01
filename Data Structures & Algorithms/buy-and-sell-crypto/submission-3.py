class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        buy = 0
        sell = 1

        while sell < len(prices):
            profit = prices[sell] - prices[buy]
            if prices[buy] < prices[sell]:
                maxProfit = max(profit, maxProfit)
            else:
                buy = sell
            
            sell += 1
        
        return maxProfit
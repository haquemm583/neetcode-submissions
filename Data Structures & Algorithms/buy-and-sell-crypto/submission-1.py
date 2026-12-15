class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        max_profit = 0

        minimum_price = prices[0]

        for sell in prices:
            max_profit = max(sell - minimum_price, max_profit)
            minimum_price = min(sell, minimum_price)
        
        return max_profit

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mp = 0
        lp = prices[0]

        for i, price in enumerate(prices):
            lp = min(price, lp)
            mp = max(mp, price - lp)
        
        return mp




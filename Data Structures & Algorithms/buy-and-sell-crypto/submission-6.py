class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mp = 0

        lp = prices[0]

        for price in prices:
            
            lp = min(lp, price)
            
            mp = max(mp, price - lp)
        return mp
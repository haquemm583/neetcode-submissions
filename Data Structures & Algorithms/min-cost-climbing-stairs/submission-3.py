class Solution:

    def minCostClimbingStairs(self, cost: List[int]) -> int:
        min_cost = 0

        dp = {}

        def climb(i):
            if i >= len(cost):
                return 0 
            if i in dp:
                return dp[i]
            
            dp[i] = cost[i] + min(climb(i + 1), climb(i + 2))
            return dp[i]
        
        stair_0 = climb(0)
        stair_1 = climb(1)

        return min(stair_0, stair_1)
            


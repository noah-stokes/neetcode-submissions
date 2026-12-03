class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp = {}
        def dfs(i):
            if i in dp:
                return dp[i]
            if i > len(cost):
                return float('inf')
            if i == len(cost):
                return 0
            
            res = cost[i] + min(dfs(i+1), dfs(i+2))
            dp[i] = res
            return res
        
        return min(dfs(0), dfs(1))
            
            



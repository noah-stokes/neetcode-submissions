class Solution:
    def climbStairs(self, n: int) -> int:
        # at each point we can take 1 step or 2 step
        dp = {}

        def dfs(i):
            if i in dp:
                return dp[i]
            if i > n:
                return 0
            if i == n:
                return 1
            
            res = dfs(i+1) + dfs(i+2)
            dp[i] = res
            return res
        
        return dfs(0)


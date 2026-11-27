class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}
        def inner(amt):
            res = float('inf')

            if amt == 0:
                return 0
            if amt in memo:
                return memo[amt]

            for coin in coins:
                if amt - coin >= 0:
                    res = min(res, 1 + inner(amt - coin))
                    
            memo[amt] = res
            return res
        
        res = inner(amount)
        
        return -1 if res == float('inf') else res

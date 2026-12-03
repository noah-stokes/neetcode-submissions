class Solution:
    def numDecodings(self, s: str) -> int:
        memo = {len(s) : 1}

        def dfs(i):
            if i in memo:
                return memo[i]
            if s[i] == '0':
                return 0
            
            # process single
            res = dfs(i+1)
            if (i+1 < len(s) and (s[i] == '1' or 
                (s[i] == '2' and s[i+1] in "0123456"))):
                # process double
                res += dfs(i+2)
            
            memo[i] = res
            return res
        
        return dfs(0)
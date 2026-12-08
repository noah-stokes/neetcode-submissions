class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {}

        def dfs(i, j):
            if (i,j) in memo:
                return memo[(i,j)]

            if i >= len(nums):
                return 0
            
            exclude = dfs(i+1, j)

            if j == -1 or nums[i] > nums[j]:
                include = 1 + dfs(i+1,i)
            else:
                include = -1

            memo[(i,j)] = max(exclude, include)
            return memo[(i,j)]


        return dfs(0,-1)



class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        # at each point we can take 1 step or 2 step
        one, two = 1, 1

        for i in range(n - 2, -1, -1):
            one, two = one + two, one

        return one

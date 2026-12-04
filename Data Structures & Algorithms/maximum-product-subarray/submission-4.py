class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = float('-inf')
        nextMin, nextMax = 1, 1

        for i in range(len(nums) - 1, -1, -1):
            curMin = min(nums[i], nums[i] * nextMin, nums[i] * nextMax)
            curMax = max(nums[i], nums[i] * nextMin, nums[i] * nextMax)

            res = max(res, curMax)

            nextMin, nextMax = curMin, curMax

        return res
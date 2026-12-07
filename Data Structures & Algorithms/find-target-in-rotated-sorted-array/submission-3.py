class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        
        while l <= r:
            mid = (l + r) // 2
            mV = nums[mid]
            
            if mV == target:
                return mid
                
            lV, rV = nums[l], nums[r]
            
            # left half is sorted
            if lV <= mV:
                if lV <= target < mV:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if mV < target <= rV:
                    l = mid + 1
                else:
                    r = mid - 1

        return -1
            


        
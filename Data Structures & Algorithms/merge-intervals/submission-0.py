class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()

        res = []
        combined = None
        i = 0
        while i < len(intervals):
            if i == len(intervals) - 1:
                if combined:
                    res.append(combined)
                else:
                    res.append(intervals[i])
                break
            if combined:
                l1, r1 = combined
            else:
                l1, r1 = intervals[i]
            l2, r2 = intervals[i+1]
            # not (r1 < l2 or r2 < l1)
            # -> r1 >= l2 and r2 >= l1
            if r1 >= l2 and r2 >= l1:
                combined = [min(l1,l2), max(r1,r2)]
            elif combined:
                res.append(combined)
                combined = None
            else: 
                res.append(intervals[i])
            
            i += 1

        return res
                



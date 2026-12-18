class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        for i in range(len(intervals)):
            nl, nr = newInterval
            cl, cr = intervals[i]
            if nl <= cr and cl <= nr:
                updated = [min(nl,cl), max(cr,nr)]
                newInterval = updated
            elif nr < cl:
                res.append(newInterval)
                newInterval = intervals[i]
            else: # on right
                res.append(intervals[i])

        res.append(newInterval)

        return res

        
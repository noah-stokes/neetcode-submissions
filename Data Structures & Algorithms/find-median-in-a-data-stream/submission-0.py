class MedianFinder:

    def __init__(self):
        self.nums = []
        self.l = 0

    def addNum(self, num: int) -> None:
        for i in range(self.l):
            if num <= self.nums[i]:
                self.nums.insert(i, num)
                self.l += 1
                return

        self.nums.append(num)
        self.l += 1

    def findMedian(self) -> float:
        if self.l == 0:
            return 0

        mid = self.l // 2

        if self.l % 2 == 1:
            return self.nums[mid]

        return (self.nums[mid - 1] + self.nums[mid]) / 2
        
        
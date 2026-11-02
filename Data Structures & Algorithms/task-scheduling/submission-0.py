class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = Counter(tasks)

        maxHeap = list(freq.values())

        heapq.heapify_max(maxHeap)

        cooldown = deque()
        
        time = 0
        while maxHeap or cooldown:
            while cooldown and cooldown[0][1] == time:
                heapq.heappush_max(maxHeap, cooldown.popleft()[0])
            
            if maxHeap:
                cur = heapq.heappop_max(maxHeap)
                cur -= 1
                if cur > 0:
                    cooldown.append([cur, time + n + 1])

            time += 1
        
        return time
            

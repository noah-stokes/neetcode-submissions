class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # build adjacency list
        adj = defaultdict(list)
        for e in edges:
            adj[e[0]].append(e[1])
            adj[e[1]].append(e[0])

        seen = set()
        res = 0
        for i in range(n):
            if i in seen:
                continue

            queue = deque([i])
            seen.add(i)

            while queue:
                #dfs
                cur = queue.pop()

                for v in adj[cur]:
                    if v not in seen:
                        queue.append(v)
                        seen.add(v)
            
            res += 1

        return res
                


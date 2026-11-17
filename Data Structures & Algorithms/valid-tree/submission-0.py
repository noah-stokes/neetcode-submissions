class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # need to check that the graph is connected and acyclic
        # run bfs and seen set

        # build adjacency list
        adj = defaultdict(list)
        for e in edges:
            adj[e[0]].append(e[1])
            adj[e[1]].append(e[0])

        queue = deque([(0, -1)])
        seen = set()

        while queue:
            curr, parent = queue.popleft()
            seen.add(curr)
            n -= 1

            for nbr in adj[curr]:
                if nbr == parent:
                    continue
                if nbr in seen:    
                    return False
                    
                queue.append((nbr, curr))

        return n == 0





class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        q = deque()
        time, fresh = 0, 0

        m, n = len(grid), len(grid[0])
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append((r, c))
        
        dirs = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        while q and fresh > 0:
            # current snapshot
            layer_len = len(q)
            
            for i in range(layer_len):
                r, c = q.popleft()

                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if (nr in range(m) and nc in range(n) 
                        and grid[nr][nc] == 1):
                        grid[nr][nc] = 2
                        q.append((nr, nc))
                        fresh -= 1
            time += 1 # after each layer loop, time goes up
        
        return time if fresh == 0 else -1
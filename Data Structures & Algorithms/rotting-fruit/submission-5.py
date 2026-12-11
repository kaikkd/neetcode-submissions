class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        time = 0
        fresh = 0
        q = deque()
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        ROWS, COLS = len(grid), len(grid[0])
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    fresh += 1
                if grid[i][j] == 2:
                    q.append((i, j))
        
        while fresh and q:
            q_len = len(q)
            for _ in range(q_len):
                r, c = q.popleft()
                for d_r, d_c in directions:
                    n_r = r + d_r
                    n_c = c + d_c
                    if n_r in range(0, ROWS) and n_c in range(0, COLS) and grid[n_r][n_c] == 1:
                        fresh -= 1
                        q.append((n_r, n_c))
                        grid[n_r][n_c] = 2
            time += 1
        
        return time if fresh == 0 else -1
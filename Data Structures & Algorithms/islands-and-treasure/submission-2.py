class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 0:
                    q.append((i, j, 0))
        
        while q:
            r, c, dis = q.popleft()
            for d_r, d_c in directions:
                n_r, n_c = d_r + r, d_c + c
                if 0 <= n_r < ROWS and 0 <= n_c < COLS and grid[n_r][n_c] == 2147483647:
                    q.append((n_r, n_c, dis+1))
                    grid[n_r][n_c] = dis+1
        
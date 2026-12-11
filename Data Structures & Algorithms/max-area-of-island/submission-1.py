class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        islands = {}
        islands_index = 0
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        def dfs(r, c, islands_index):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or grid[r][c] == 0:
                return
            
            islands[islands_index] = islands.get(islands_index, 0) + 1
            grid[r][c] = 0
            for d_r, d_c in directions:
                n_r = d_r + r
                n_c = d_c + c
                dfs(n_r, n_c, islands_index)
        

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    dfs(i, j, islands_index)
                    islands_index += 1

        return max(islands.values()) if islands.values() else 0
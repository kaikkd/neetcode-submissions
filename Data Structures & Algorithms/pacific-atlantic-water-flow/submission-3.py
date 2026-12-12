class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pac, atl = set(), set()
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        def dfs(r, c, prev, visited):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or (r, c) in visited or heights[r][c] < prev:
                return
            
            visited.add((r, c))
            for d_r, d_c in directions:
                n_r, n_c = d_r + r, d_c + c
                dfs(n_r, n_c, heights[r][c], visited)
        
        for i in range(ROWS):
            dfs(i, 0, heights[i][0], pac)
            dfs(i, COLS-1, heights[i][COLS-1], atl)
        
        for j in range(COLS):
            dfs(0, j, heights[0][j], pac)
            dfs(ROWS-1, j, heights[ROWS-1][j], atl)
        
        return [[i, j] for i, j in pac & atl]

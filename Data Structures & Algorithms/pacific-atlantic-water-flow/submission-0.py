class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])

        pacific_set = set()
        atlantic_set = set()

        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        res = []

        def dfs(r,c,visit, prevHeight):
            if ((r,c) in visit or
                (r < 0 or c < 0) or 
                (r == ROWS or c == COLS) or
                heights[r][c] < prevHeight):
                return
            
            visit.add((r,c))

            for dx, dy in directions:
                nr, nc = r + dx, c + dy
                dfs(nr,nc,visit,heights[r][c])

        for row in range(ROWS):
            dfs(row,0, pacific_set, heights[row][0])
            dfs(row,COLS-1, atlantic_set, heights[row][COLS-1])

        for col in range(COLS):
            dfs(0,col,pacific_set,heights[0][col])
            dfs(ROWS-1,col,atlantic_set,heights[ROWS-1][col])
        
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in pacific_set and (r,c) in atlantic_set:
                    res.append([r,c])
        
        return res

        



        
            
        
        
        
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pac, atl = set(), set()
        ROWS, COLS = len(heights), len(heights[0])
        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        res = []

        def dfs(r,c,visit,prevHeight):
            #base cases
            if((r,c) in visit or 
                (r < 0 or c < 0) or
                (r == ROWS or c == COLS) or
                (prevHeight > heights[r][c])):
                return

            visit.add((r,c))
            
            for dx,dy in directions:
                nr,nc = r + dx, c + dy
                dfs(nr,nc,visit,heights[r][c])
    

        for col in range(COLS):
            dfs(0,col,pac,heights[0][col])
            dfs(ROWS-1,col,atl,heights[ROWS-1][col])
        
        for row in range(ROWS):
            dfs(row,0,pac,heights[row][0])
            dfs(row,COLS-1,atl,heights[row][COLS-1])
        
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in pac and (r,c) in atl:
                    res.append([r,c])
        
        return res



        
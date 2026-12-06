class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        landCount = 0
        visited = set()
        queue = deque()
        inf = 2147483647
        rows = len(grid)
        cols = len(grid[0])
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    queue.append((i, j, 1))
                elif grid[i][j] == inf:
                    landCount += 1
        
        while queue and landCount:
            row, col, distance = queue.popleft()
            if row + 1 < rows and grid[row+1][col] == inf:
                queue.append((row + 1, col, distance + 1))
                grid[row+1][col] = distance
            if row - 1 >= 0 and grid[row-1][col] == inf:
                queue.append((row - 1, col, distance + 1))
                grid[row-1][col] = distance
            if col + 1 < cols and grid[row][col + 1] == inf:
                queue.append((row, col + 1, distance + 1))
                grid[row][col + 1] = distance
            if col - 1 >= 0 and grid[row][col - 1] == inf:
                queue.append((row, col -1 , distance + 1))
                grid[row][col - 1] = distance   
            landCount -= 1

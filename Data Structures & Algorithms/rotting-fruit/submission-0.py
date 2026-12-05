class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        queue = deque()
        minutes = 0
        rows = len(grid)
        cols = len(grid[0])
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    fresh += 1
                if grid[i][j] == 2:
                    queue.append((i,j))
        while queue and fresh >= 1:
            queue_len = len(queue)
            for i in range(queue_len):
                row, col = queue.popleft()
                if row - 1 >= 0:
                    if grid[row-1][col] == 1:
                        grid[row-1][col] = 2
                        queue.append((row-1, col))
                        fresh -= 1
                if row + 1 < rows:
                    if grid[row+1][col] == 1:
                        grid[row+1][col] = 2
                        queue.append((row+1, col))
                        fresh -=1
                if col - 1 >= 0:
                    if grid[row][col-1] == 1:
                        grid[row][col-1] = 2
                        queue.append((row, col-1))
                        fresh -=1
                if col +1 < cols:
                    if grid[row][col+1] == 1:
                        grid[row][col+1] = 2
                        queue.append((row, col+1))
                        fresh -=1
            minutes += 1
        return minutes if fresh == 0 else -1
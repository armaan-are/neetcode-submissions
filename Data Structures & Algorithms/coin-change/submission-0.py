class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        queue = deque([amount])
        visited = {amount}
        count = 0
        while queue:
            for i in range(len(queue)):
                node = queue.popleft()

                if node == 0:
                    return count
                
                for coin in coins:
                    neighbor = node - coin
                    if neighbor >= 0 and neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)
            count += 1
        return  -1
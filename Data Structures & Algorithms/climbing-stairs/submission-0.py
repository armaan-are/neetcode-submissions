class Solution:
    def climbStairs(self, n: int) -> int:
        cache = {}

        def dfs(stairs):
            if stairs == 0:
                return
            if stairs in cache:
                return cache[stairs]

            cache[stairs] = 1
            
            dfs(n-1)
            dfs(n-2)

        dfs(n)

        return sum(cache.values())
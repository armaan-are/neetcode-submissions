class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0 for i in range(len(temperatures))]
        stack = []
        for i, j in enumerate(temperatures):
            while stack and j > stack[-1][1]:
                index, temp = stack.pop()
                result[index] = i - index
            stack.append((i, j))
        return result
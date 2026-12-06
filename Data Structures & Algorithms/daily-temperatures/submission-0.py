class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0 for i in range(len(temperatures))]
        stack = []
        for i, j in enumerate(temperatures):
            while stack:
                if j > stack[-1]:
                    index, temp = stack.pop()
                    output[index] = i - index
                else:
                    stack.append(i, j) 
        return result
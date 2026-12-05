class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        output = [intervals[0]]
        for num in intervals[1:]:
            if num[0] in range(output[-1][0], output[-1][-1]+1):
                output[-1][-1] = max(num[-1], output[-1][-1])
            else:
                output.append(num)
        return output
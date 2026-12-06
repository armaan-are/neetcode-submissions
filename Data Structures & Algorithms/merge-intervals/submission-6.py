class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) == 1:
            return intervals
        intervals.sort()
        output = []
        for i in range(1, len(intervals)):
            if intervals[i-1][-1] >= intervals[i][0]:
                output.append([intervals[i-1][0], max(intervals[i-1][-1], intervals[i][-1])])
            else:
                output.append(intervals[i])
        return output

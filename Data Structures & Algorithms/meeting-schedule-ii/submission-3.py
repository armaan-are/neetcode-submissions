"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals) == 0:
            return 0
        heap = []
        heapq.heapify(heap)
        meetings = []
        rooms = 1
        for i in range(len(intervals)):
            meetings.append((intervals[i].end, intervals[i].start))
        meetings.sort()
        heapq.heappush(heap, meetings[0])
        for i in range(1, len(meetings)):
            heapq.heappush(heap, meetings[i])
            oldend, oldstart = heap[0]
            end_time, start_time = meetings[i]
            if start_time < oldend:
                rooms += 1
            else:
                heapq.heappop(heap)
        return rooms
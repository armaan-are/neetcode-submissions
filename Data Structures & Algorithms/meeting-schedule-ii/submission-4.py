"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        heap = []
        intervals.sort(key = lambda x : x.start)
        for meeting in intervals:
            if heap:
                if meeting.start < heap[0]:
                    heapq.heappush(heap, meeting.end)
                else:
                    heapq.heappop(heap)
                    heapq.heappush(heap, meeting.end)
            else:
                heapq.heappush(heap, meeting.end)
        return len(heap)
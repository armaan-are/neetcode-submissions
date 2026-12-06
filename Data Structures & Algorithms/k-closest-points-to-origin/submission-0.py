class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        output = []
        heap = []
        heapq.heapify(heap)
        for num in points:
            x, y = num
            distance = math.sqrt((x*x)+(y*y))
            heapq.heappush(heap, (distance * -1, x, y))
            if len(heap) > k:
                heapq.heappop(heap)
        for distance, x, y in heap:
            output.append([x, y])
        return output

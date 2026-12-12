class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # Keeping MinHeap of size k of tuple (distance, [x, y])
        max_heap = []

        for point in points:
            distance = math.sqrt((point[0] - 0)**2 + (point[1] - 0)**2)
            heapq.heappush(max_heap, (-distance, [point[0], point[1]]))

            if len(max_heap) > k:
                heapq.heappop(max_heap)
        
        res = []
        for i in range(k):
            res.append(heapq.heappop(max_heap)[1])
        
        return res
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        if k >= len(points):
            return points

        heap = []
        heapq.heapify(heap)


        for point in points:
            d = math.sqrt(math.pow((point[0]), 2) + math.pow((point[1]), 2))
            heapq.heappush(heap, [d, point])

        sol = []
        while k > 0:
            closest = heapq.heappop(heap)
            sol.append(closest[1])
            k -= 1

        return sol
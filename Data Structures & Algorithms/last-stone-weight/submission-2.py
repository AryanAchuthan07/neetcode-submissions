class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i in range(len(stones)):
            stones[i] *= -1
        heapq.heapify(stones)

        while len(stones) > 1:
            r1 = heapq.heappop(stones) * -1
            r2 = heapq.heappop(stones) * -1

            if r1 == r2:
                continue
            elif r1 < r2:
                heapq.heappush(stones, (r2-r1) * -1)
            else:
                heapq.heappush(stones, (r1-r2) * -1)

        if stones:
            return stones[0]*-1
        return 0
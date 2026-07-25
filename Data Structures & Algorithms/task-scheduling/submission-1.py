class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        max_heap = []
        count = {}
        i = n
        time = 0

        for task in tasks:
            if task in count:
                count[task] += 1
            else:
                count[task] = 1
        
        for c in count.values():
            max_heap.append(-c)
        
        heapq.heapify(max_heap)
        while max_heap:
            cycle = []
            while i >= 0 and max_heap:
                task = heapq.heappop(max_heap) * -1 - 1
                if task != 0:
                    cycle.append(task*-1)
                i -= 1
                time += 1

            if cycle and i >= 0:
                time += i+1
                
            for item in cycle:
                heapq.heappush(max_heap, item)
        
            i = n

        return time
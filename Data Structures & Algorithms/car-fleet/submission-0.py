class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        longest_time = 0

        cars = {}
        for i in range(len(position)):
            cars[position[i]] = speed[i]

        position = sorted(position)
        index = len(position) - 1

        while index >= 0:
            v = cars[position[index]]
            t = (target-position[index])/v

            if t > longest_time:
                longest_time = t
                fleets += 1

            index -= 1
        
        return fleets
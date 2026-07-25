from bisect import bisect_right

class TimeMap:

    def __init__(self):
        self.times = {}  # key -> (sorted list of timestamps, list of values)

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.times:
            self.times[key] = ([], [])
        self.times[key][0].append(timestamp)
        self.times[key][1].append(value)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.times:
            return ""
        timestamps, values = self.times[key]
        i = bisect_right(timestamps, timestamp) - 1
        return values[i] if i >= 0 else ""
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        islands = 0
        visited = set()
        move = [(-1, 0), (1, 0), (0, 1), (0, -1)]

        def bfs(row, col):
            queue = collections.deque()
            visited.add((row, col))
            queue.append((row, col))

            while queue:
                r, c = queue.popleft()
                for rdr, cdr in move:
                    if (rdr+r < rows and rdr+r >= 0
                    and cdr+c < cols and cdr+c >= 0 and
                    (rdr+r, cdr+c) not in visited
                    and grid[rdr+r][cdr+c] == "1"):
                        visited.add((rdr+r, cdr+c))
                        queue.append((rdr+r, cdr+c))


        for r in range(rows):
            for c in range (cols):
                if (grid[r][c] == "1" and
                (r, c) not in visited):
                    bfs(r, c)
                    islands += 1
        
        return islands
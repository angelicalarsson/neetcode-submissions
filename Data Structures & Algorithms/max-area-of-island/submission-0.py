class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0
        ROWS, COLS = len(grid), len(grid[0])
        island = set()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    area = 0
                    grid[r][c] = 0
                    island.add((r, c))

                    while island:
                        cr, cc = island.pop()
                        area += 1
                        for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
                            nr, nc = cr + dr, cc + dc
                            if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == 1:
                                grid[nr][nc] = 0
                                island.add((nr, nc))
                    max_area = max(max_area, area)

        return max_area

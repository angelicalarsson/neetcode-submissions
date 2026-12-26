class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        rows, cols = len(grid), len(grid[0])
        fresh = minutes = 0
        deque = collections.deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    deque.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        while deque and fresh > 0:
            for _ in range(len(deque)):
                r, c = deque.popleft()

                for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
                    nr, nc = r + dr, c + dc

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        deque.append((nr, nc))
            minutes += 1

        return minutes if fresh == 0 else -1

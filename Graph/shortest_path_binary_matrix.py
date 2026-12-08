from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid):
        n = len(grid)

        # Check starting and ending cells
        if grid[0][0] != 0 or grid[n - 1][n - 1] != 0:
            return -1

        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]

        queue = deque([(0, 0, 1)])

        # Mark starting cell as visited
        grid[0][0] = 1

        while queue:
            row, col, distance = queue.popleft()

            # Destination reached
            if row == n - 1 and col == n - 1:
                return distance

            for dr, dc in directions:
                new_row = row + dr
                new_col = col + dc

                if (
                    0 <= new_row < n
                    and 0 <= new_col < n
                    and grid[new_row][new_col] == 0
                ):
                    grid[new_row][new_col] = 1

                    queue.append((
                        new_row,
                        new_col,
                        distance + 1
                    ))

        return -1

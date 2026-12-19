from collections import deque

class Solution:
    def solve(self, board):
        if not board or not board[0]:
            return

        rows = len(board)
        cols = len(board[0])

        queue = deque()

        # Find boundary O cells
        for r in range(rows):
            for c in range(cols):
                if (
                    r == 0 or r == rows - 1
                    or c == 0 or c == cols - 1
                ):
                    if board[r][c] == "O":
                        board[r][c] = "#"
                        queue.append((r, c))

        directions = [
            (1, 0), (-1, 0),
            (0, 1), (0, -1)
        ]

        # BFS to mark safe cells
        while queue:
            r, c = queue.popleft()

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and board[nr][nc] == "O"
                ):
                    board[nr][nc] = "#"
                    queue.append((nr, nc))

        # Capture surrounded regions
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "#":
                    board[r][c] = "O"

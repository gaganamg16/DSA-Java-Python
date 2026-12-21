class Solution:
    def exist(self, board, word):
        rows = len(board)
        cols = len(board[0])

        def dfs(r, c, index):
            if index == len(word):
                return True

            if (
                r < 0 or r >= rows
                or c < 0 or c >= cols
                or board[r][c] != word[index]
            ):
                return False

            original = board[r][c]

            # Mark cell as visited
            board[r][c] = "#"

            directions = [
                (1, 0),
                (-1, 0),
                (0, 1),
                (0, -1)
            ]

            for dr, dc in directions:
                if dfs(r + dr, c + dc, index + 1):
                    board[r][c] = original
                    return True

            # Backtrack
            board[r][c] = original

            return False

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    if dfs(r, c, 0):
                        return True

        return False

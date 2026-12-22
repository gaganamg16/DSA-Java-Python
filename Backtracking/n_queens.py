class Solution:
    def solveNQueens(self, n):
        board = [["."] * n for _ in range(n)]

        result = []

        cols = set()
        diagonals = set()
        anti_diagonals = set()

        def backtrack(row):
            if row == n:
                result.append(
                    ["".join(r) for r in board]
                )
                return

            for col in range(n):

                diagonal = row - col
                anti_diagonal = row + col

                if (
                    col in cols
                    or diagonal in diagonals
                    or anti_diagonal in anti_diagonals
                ):
                    continue

                # Place queen
                board[row][col] = "Q"

                cols.add(col)
                diagonals.add(diagonal)
                anti_diagonals.add(anti_diagonal)

                backtrack(row + 1)

                # Backtrack
                board[row][col] = "."

                cols.remove(col)
                diagonals.remove(diagonal)
                anti_diagonals.remove(anti_diagonal)

        backtrack(0)

        return result

class Solution:
    def pacificAtlantic(self, heights):
        if not heights or not heights[0]:
            return []

        rows = len(heights)
        cols = len(heights[0])

        pacific = set()
        atlantic = set()

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def dfs(r, c, visited):
            visited.add((r, c))

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and (nr, nc) not in visited
                    and heights[nr][nc] >= heights[r][c]
                ):
                    dfs(nr, nc, visited)

        # Pacific: top and left borders
        for r in range(rows):
            dfs(r, 0, pacific)

        for c in range(cols):
            dfs(0, c, pacific)

        # Atlantic: bottom and right borders
        for r in range(rows):
            dfs(r, cols - 1, atlantic)

        for c in range(cols):
            dfs(rows - 1, c, atlantic)

        return [
            [r, c]
            for r, c in pacific & atlantic
        ]

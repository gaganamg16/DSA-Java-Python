class Solution:
    def minCostConnectPoints(self, points):
        n = len(points)

        visited = [False] * n
        min_dist = [float('inf')] * n

        min_dist[0] = 0
        total_cost = 0

        for _ in range(n):
            current = -1

            # Find the nearest unvisited point
            for i in range(n):
                if not visited[i]:
                    if current == -1 or min_dist[i] < min_dist[current]:
                        current = i

            visited[current] = True
            total_cost += min_dist[current]

            # Update distances to unvisited points
            x1, y1 = points[current]

            for j in range(n):
                if not visited[j]:
                    x2, y2 = points[j]

                    distance = abs(x1 - x2) + abs(y1 - y2)

                    min_dist[j] = min(min_dist[j], distance)

        return total_cost

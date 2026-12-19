class Solution:
    def findTheCity(self, n, edges, distanceThreshold):
        INF = float('inf')

        dist = [[INF] * n for _ in range(n)]

        for i in range(n):
            dist[i][i] = 0

        for u, v, weight in edges:
            dist[u][v] = weight
            dist[v][u] = weight

        # Floyd-Warshall algorithm
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    dist[i][j] = min(
                        dist[i][j],
                        dist[i][k] + dist[k][j]
                    )

        result = -1
        smallest_count = INF

        for i in range(n):
            count = 0

            for j in range(n):
                if i != j and dist[i][j] <= distanceThreshold:
                    count += 1

            if count <= smallest_count:
                smallest_count = count
                result = i

        return result

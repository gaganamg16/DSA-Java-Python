import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times, n, k):
        graph = defaultdict(list)

        # Build adjacency list
        for u, v, w in times:
            graph[u].append((v, w))

        # Initialize distances
        distances = [float('inf')] * (n + 1)
        distances[k] = 0

        # Min-heap: (distance, node)
        heap = [(0, k)]

        while heap:
            current_dist, node = heapq.heappop(heap)

            # Ignore outdated distances
            if current_dist > distances[node]:
                continue

            for neighbor, weight in graph[node]:
                new_dist = current_dist + weight

                if new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    heapq.heappush(heap, (new_dist, neighbor))

        # Check whether all nodes received the signal
        answer = max(distances[1:])

        return answer if answer != float('inf') else -1

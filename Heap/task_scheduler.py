from collections import Counter
import heapq

class Solution:
    def leastInterval(self, tasks, n):
        freq = Counter(tasks)

        # Python heapq is a min heap.
        # Negative frequencies simulate a max heap.
        heap = [-count for count in freq.values()]
        heapq.heapify(heap)

        time = 0

        while heap:
            cycle = n + 1
            used = []

            while cycle > 0 and heap:
                count = heapq.heappop(heap)
                count += 1  # Reduce remaining frequency

                if count < 0:
                    used.append(count)

                time += 1
                cycle -= 1

            for count in used:
                heapq.heappush(heap, count)

            if heap:
                time += cycle

        return time

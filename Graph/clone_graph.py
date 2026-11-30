class Solution:
    def cloneGraph(self, node):
        if not node:
            return None

        old_to_new = {}

        def dfs(current):
            if current in old_to_new:
                return old_to_new[current]

            clone = Node(current.val)
            old_to_new[current] = clone

            for neighbor in current.neighbors:
                clone.neighbors.append(dfs(neighbor))

            return clone

        return dfs(node)

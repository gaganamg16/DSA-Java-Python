class Solution:
    def combinationSum2(self, candidates, target):
        candidates.sort()
        result = []
        path = []

        def backtrack(start, remaining):
            if remaining == 0:
                result.append(path.copy())
                return

            if remaining < 0:
                return

            for i in range(start, len(candidates)):

                # Skip duplicate values at the same level
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                # No need to continue if value is too large
                if candidates[i] > remaining:
                    break

                path.append(candidates[i])

                backtrack(i + 1, remaining - candidates[i])

                # Backtrack
                path.pop()

        backtrack(0, target)

        return result

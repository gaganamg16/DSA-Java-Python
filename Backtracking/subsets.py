class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        current = []

        def backtrack(index):
            if index == len(nums):
                result.append(current[:])
                return

            # Include the current element
            current.append(nums[index])
            backtrack(index + 1)

            # Remove it and explore without it
            current.pop()
            backtrack(index + 1)

        backtrack(0)

        return result

class Solution:
    def rob(self, nums):
        prev1 = 0
        prev2 = 0

        for money in nums:
            current = max(prev1, prev2 + money)

            prev2 = prev1
            prev1 = current

        return prev1


solution = Solution()

print(solution.rob([1, 2, 3, 1]))
print(solution.rob([2, 7, 9, 3, 1]))
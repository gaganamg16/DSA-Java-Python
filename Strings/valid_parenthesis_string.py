class Solution:
    def checkValidString(self, s):
        low = 0
        high = 0

        for char in s:

            if char == '(':
                low += 1
                high += 1

            elif char == ')':
                low -= 1
                high -= 1

            else:
                low -= 1
                high += 1

            # Minimum open parentheses cannot be negative
            low = max(low, 0)

            # Too many closing parentheses
            if high < 0:
                return False

        return low == 0

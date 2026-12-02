class Solution:
    def partition(self, s):
        result = []
        path = []

        def is_palindrome(text):
            return text == text[::-1]

        def backtrack(start):
            if start == len(s):
                result.append(path[:])
                return

            for end in range(start, len(s)):
                substring = s[start:end + 1]

                if is_palindrome(substring):
                    path.append(substring)

                    backtrack(end + 1)

                    path.pop()

        backtrack(0)

        return result

class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:

        result = []
        current = []

        def backtrack(index):

            # Four segments are created
            if len(current) == 4:

                if index == len(s):
                    result.append(".".join(current))

                return

            # Try segments of length 1, 2, and 3
            for length in range(1, 4):

                if index + length > len(s):
                    break

                segment = s[index:index + length]

                # Leading zero is not allowed
                if len(segment) > 1 and segment[0] == "0":
                    continue

                # Segment must be <= 255
                if int(segment) > 255:
                    continue

                current.append(segment)

                backtrack(index + length)

                current.pop()

        backtrack(0)

        return result

class Solution:
    def minLength(self, s: str) -> int:
        minLength = float("inf")

        stack = [s]

        while stack:
            cur = stack.pop()
            minLength = min(minLength, len(cur))
            for i in range(len(cur)-1):
                if cur[i:i+2] == "AB" or cur[i:i+2] == "CD":
                    if i < len(cur)-2:
                        stack.append(cur[:i]+cur[i+2:])
                    else:
                        stack.append(cur[:i])

        return minLength

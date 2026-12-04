class Solution:
    def maxScore(self, s: str) -> int:
        zeros = {}
        ones = {}
        zeros["0"] = 1
        zeros["1"] = 0
        ones["0"] = 0
        ones["1"] = 1
        for i in range(len(s)):
            if s[i]=="0":
                zero = True
            else:
                zero = False
            if s[:i+1] not in zeros or s[:i+1] not in ones:
                if zero:
                    zeros[s[:i+1]] = zeros[s[:i]]+1
                    ones[s[:i+1]] = ones[s[:i]]
                else:
                    zeros[s[:i+1]] = zeros[s[:i]]
                    ones[s[:i+1]] = ones[s[:i]]+1
            if s[-(i+1)]=="0":
                zero = True
            else:
                zero = False
            if (s[-(i+1):] not in zeros or s[-(i+1):] not in ones):
                if zero:
                    zeros[s[-(i+1):]] = zeros[s[-(i):]]+1
                    ones[s[-(i+1):]] = ones[s[-(i):]]
                else:
                    zeros[s[-(i+1):]] = zeros[s[-(i):]]
                    ones[s[-(i+1):]] = ones[s[-(i):]]+1
        curMax = 0
        for i in range(len(s)-1):
            #print(f"checking {s[:i+1]} score: {zeros[s[:i+1]]} and {s[i+1:]} score: {ones[s[i+1:]]}")
            curMax = max(zeros[s[:i+1]]+ones[s[i+1:]], curMax)
        return curMax
            

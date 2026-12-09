class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        swaps = []
        if set(list(s1))!=set(list(s2)):
            return False
        for i in range(len(s1)):
            if s1[i]!=s2[i]:
                if len(swaps)==0:
                    swaps.append(s1[i])
                    swaps.append(s2[i])
                else:
                    if s1[i]!=swaps[-1] or s2[i]!=swaps[0]:
                        return False
        print(swaps)
        return True

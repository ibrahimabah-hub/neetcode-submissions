class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        could = {}
        couldnt = set()

        for i in trust:
            if i[0] not in couldnt:
                couldnt.add(i[0])
            could[i[1]] = could.get(i[1], set())
            if i[0] not in could[i[1]]:
                could[i[1]].add(i[0])

        for i in range(1, n+1):
            if i in couldnt or i not in could:
                continue
            if len(could[i])==n-1:
                return i
        return -1
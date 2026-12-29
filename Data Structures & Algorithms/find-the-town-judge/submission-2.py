class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        if not trust and n==1:
            return 1
        
        judge = set()
        pairs = trust
        trust = [0] * (n+1)
        
        for pair in pairs:
            #print(pair)
            trust[pair[0]]=float("-inf")
            if trust[pair[1]] >=0:
                trust[pair[1]]+=1
            if trust[pair[1]]==n-1 and pair[1] not in judge:
                judge.add(pair[1])
        cand = -1
        for num in judge:
            if trust[num] == n-1:
                cand = num
                break
        return cand

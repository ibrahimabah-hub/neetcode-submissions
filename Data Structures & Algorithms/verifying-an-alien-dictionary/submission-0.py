class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        hierarchy = {}
        for i in range(len(order)):
            hierarchy[order[i]] = i
        status = True
        for i in range(len(words)-1):
            if status == False:
                break
            l = words[i]
            r = words[i+1]
            for j in range(len(l)):
                if j>=len(r):
                    if r==l[:j]:
                        print(f"{r} is a subset of {l}")
                        status = False
                    break
                if hierarchy[l[j]]>hierarchy[r[j]]:
                    print(f"{r[j]} is before {l[j]}")
                    status = False
                    break
                elif hierarchy[l[j]]<hierarchy[r[j]]:
                    break

            
        return status
                
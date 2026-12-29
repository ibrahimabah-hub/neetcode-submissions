class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        deadends = set(deadends)

        out = float("inf")

        q = collections.deque()
        q.append((0, "0000"))
        seen = {}

        while(q):
            turns, cur = q.popleft()
            if cur in deadends:
                continue
            if cur == target:
                out = min(out, turns)
                continue

            if cur in seen:
                continue

            seen[cur]=turns
            
            for i in range(4):
                check1 = list(cur)
                check2 = list(cur)
                check1[i] = str((int(check1[i])-1)%10)
                check2[i] = str((int(check2[i])+1)%10)
                q.append((turns+1, "".join(check1)))
                q.append((turns+1, "".join(check2)))

        #print(len(seen))
        #for key in seen.keys():
            #print(key)
        if out!= float("inf"):
            return out
        return -1

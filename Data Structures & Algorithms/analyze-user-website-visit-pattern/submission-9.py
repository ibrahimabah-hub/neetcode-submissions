class Solution:
    def mostVisitedPattern(self, username: List[str], timestamp: List[int], website: List[str]) -> List[str]:
        
        behavior = list(zip(username, timestamp, website))
        behavior.sort(key = lambda x: x[1])

        people = {}

        for b in behavior:
            people[b[0]] = people.get(b[0], [])
            people[b[0]].append(b[2])
        print(people)
        patterns = {}
        hs = 0
        for p, arr in people.items():
            if len(arr)<3:
                continue
            for i in range(len(arr)-2):
                for j in range(i+1, len(arr)-1):
                    for k in range(j+1, len(arr)):
                        pattern = (arr[i], arr[j], arr[k])
                        patterns[pattern] = patterns.get(pattern, set())
                        if p not in patterns[pattern]:
                            patterns[pattern].add(p)
        print(patterns)
        candidates = []
        for pattern,c in patterns.items():
            if not candidates or len(patterns[tuple(candidates[-1].split())])<len(c):
                candidates.clear()
                candidates.append(" ".join(pattern))
            elif len(c)==len(patterns[tuple(candidates[-1].split())]):
                candidates.append(" ".join(pattern))
        print(candidates)
        return sorted(candidates)[0].split()
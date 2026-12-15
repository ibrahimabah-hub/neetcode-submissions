class Solution:
    def validateBinaryTreeNodes(self, n: int, leftChild: List[int], rightChild: List[int]) -> bool:
        parents = {}
        children = {}
        root_cand = set()
        
        for i in range(n):
            children[i] = children.get(i, [])
            if i not in parents:
                root_cand.add(i)
            l = leftChild[i]
            r = rightChild[i]
            if l>=0:
                children[i].append(l)
                if l in parents:
                    print(f"Loop at {i}/{parents[l]}->{l}")
                    return False
                parents[l] = i
                if l in root_cand:
                    root_cand.remove(l)
            if r>=0:
                children[i].append(r)
                if r in parents:
                    print(f"Loop at {i}/{parents[r]}->{r}")
                    return False
                parents[r] = i
                if r in root_cand:
                    root_cand.remove(r)
            if len(children[i])<1:
                children.pop(i)
        
        if not root_cand or len(root_cand)>1:
            print("No root")
            return False
            
        q = collections.deque()
        seen = set()

        q.append(list(root_cand)[0])

        while q:
            cur = q.popleft()

            if cur in seen:
                print(f"loop at {cur}")
                return False
            seen.add(cur)

            if cur in children:
                for child in children[cur]:
                    q.append(child)

        if len(seen)!=n:
            print(f"only {len(seen)} nodes seen")
            return False

        return True

        
class Solution:
    def findLucky(self, arr: List[int]) -> int:
        count = {}
        candidates = set()
        for num in arr:
            count[num] = count.get(num, 0)+1
            if count[num]==num and num not in candidates:
                candidates.add(num)
            if num in candidates and count[num]!=count[num]:
                candidates.remove(num)
        
        cur = -1
        for num in candidates:
            if count[num]==num:
                cur = max(num, cur)

        return cur
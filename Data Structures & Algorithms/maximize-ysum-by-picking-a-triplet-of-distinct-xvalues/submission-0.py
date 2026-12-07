class Solution:
    def maxSumDistinctTriplet(self, x: List[int], y: List[int]) -> int:
        items = list(zip(x,y))
        items.sort(key = lambda x: x[1], reverse=True)
        output = 0
        used = set()
        for x,y in items:
            if x not in used:
                output+=y
                print(f"adding {y} from {x}")
                used.add(x)
            if len(used)==3:
                return output
        return -1
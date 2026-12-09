class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.nums = nums
        heapq.heapify_max(self.nums)

    def add(self, val: int) -> int:
        heapq.heappush_max(self.nums, val)
        ks = heapq.nlargest(self.k, self.nums)
        heapq.heapify(ks)
        #print(ks)
        return heapq.heappop(ks)

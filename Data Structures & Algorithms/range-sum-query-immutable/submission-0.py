class NumArray:

    def __init__(self, nums: List[int]):
        self.ranges = [0]
        
        for num in nums:
            self.ranges.append(num+self.ranges[-1])

    def sumRange(self, left: int, right: int) -> int:
        print(self.ranges)
        return self.ranges[right+1]-self.ranges[left]
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        
        l = 0
        r = len(nums) -1
        out = r + 1
        while l<=r:
            idx = (l + r)//2
            if nums[idx]==target:
                return idx
            if nums[idx]<=target:
                l = idx +1
            else:
                out = idx
                r = idx -1
        
        return out
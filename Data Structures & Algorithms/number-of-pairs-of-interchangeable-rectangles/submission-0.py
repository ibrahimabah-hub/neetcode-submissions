class Solution:
    def interchangeableRectangles(self, rectangles: List[List[int]]) -> int:
        ratios = {}
        out = 0
        for arr in rectangles:
            ratio = arr[0]/arr[1]
            ratios[ratio] = ratios.get(ratio, 0)
            if ratios[ratio]>0:
                out+=ratios[ratio]
            ratios[ratio]+=1
        return out
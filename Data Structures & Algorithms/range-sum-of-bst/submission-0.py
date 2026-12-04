# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:
        
        seen = set()
        q = collections.deque()

        q.append(root)
        out = 0
        while(q):
            cur = q.popleft()
            if cur in seen:
                continue
            seen.add(cur)
            if cur.val>=low and cur.val<=high:
                out+=(cur.val)
            if cur.val>low and cur.left:
                q.append(cur.left)
            if cur.val<high and cur.right:
                q.append(cur.right)
            
        return out
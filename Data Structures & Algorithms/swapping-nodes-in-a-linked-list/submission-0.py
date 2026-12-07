# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        fromEnd = []
        fromBeg = None
        count = 0
        cur = ListNode(0, head)

        while(cur.next):
            fromEnd.append(cur)
            count+=1
            if count==k:
                fromBeg = cur
            if len(fromEnd)>k:
                fromEnd.pop(0)
            cur = cur.next

        fromEnd = fromEnd[0]
        print(fromEnd.val)
        print(fromBeg.val)

        tmp = fromEnd.next.val
        fromEnd.next.val = fromBeg.next.val
        fromBeg.next.val = tmp

        return head

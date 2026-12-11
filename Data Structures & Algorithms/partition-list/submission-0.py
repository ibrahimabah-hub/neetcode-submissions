# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        
        left = ListNode()
        root = ListNode()
        lcur = ListNode
        lcur.next = head
        left.next = lcur
        root.next = head
        rcur = ListNode()
        right = rcur

        cur = head
        while(cur):
            if cur.val<x:
                lcur.next = cur
                lcur = lcur.next
                cur = cur.next
                lcur.next = None
            else:
                rcur.next = cur
                rcur = rcur.next
                cur = cur.next
                rcur.next = None

        lcur.next = right.next
        return left.next.next

        

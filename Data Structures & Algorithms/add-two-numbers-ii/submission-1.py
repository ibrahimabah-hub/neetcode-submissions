# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        node1 = l1
        node2 = l2
        cur1 = node1.val
        cur2 = node2.val

        while(node1.next):
            cur1 *= 10
            node1 = node1.next
            cur1 += node1.val
        
        while(node2.next):
            cur2 *= 10
            node2 = node2.next
            cur2 += node2.val

        cur = cur1+cur2
        if cur == 0:
            return ListNode()
        node = None
        while cur>0:
            place = ListNode(val = int(cur%10), next=node)
            cur//=10
            node = place

        return node

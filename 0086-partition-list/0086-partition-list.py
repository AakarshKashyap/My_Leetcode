# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def partition(self, head, x):
        headA = ListNode(0)
        headB = ListNode(0)
        t1 = headA
        t2 = headB
        curr = head
        while curr:
            if curr.val < x:
                t1.next = curr
                t1 = t1.next
            else:
                t2.next = curr
                t2 = t2.next
            curr = curr.next
        t2.next = None
        t1.next = headB.next
        return headA.next
       
        
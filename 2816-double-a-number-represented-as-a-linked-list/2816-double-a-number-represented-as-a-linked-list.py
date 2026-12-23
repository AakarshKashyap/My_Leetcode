# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverse(self, node):
        prev = None
        curr = node
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        return prev
    def doubleIt(self, head):
        reverse_list = self.reverse(head)
        carry = 0
        curr = reverse_list
        prev = None
        while curr:
            new_val = curr.val * 2 + carry
            curr.val = new_val % 10
            carry = 1 if new_val > 9 else 0
            prev = curr
            curr = curr.next
        if carry:
            prev.next = ListNode(carry)
        res = self.reverse(reverse_list)
        return res
        
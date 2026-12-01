# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        start = head
        mid = head

        def reverse(head):
            curr = head
            prev = None

            while curr is not None:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp

            return prev

        while mid and mid.next is not None:
            start = start.next
            mid = mid.next.next

        reversed = reverse(start.next)
        start.next = None

        curr = head
        revCurr = reversed

        while revCurr:
            temp1 = curr.next
            temp2 = revCurr.next
            curr.next = revCurr
            revCurr.next = temp1
            curr = temp1
            revCurr = temp2


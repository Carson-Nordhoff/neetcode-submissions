# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        
        dummy = ListNode(0, head)
        start = dummy
        current = head
        length = 0

        while current:
            length += 1
            current = current.next

        current = head
        prev = None
        dummy2 = None

        for _ in range(length//k):

            dummy2 = current

            for _ in range(k):

                temp = current.next
                current.next = prev
                prev = current
                current = temp

            dummy2.next = current
            start.next = prev
            start = dummy2

        return dummy.next
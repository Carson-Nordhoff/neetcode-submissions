import heapq

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        dummy = ListNode()
        start = dummy

        curr1 = list1
        curr2 = list2

        while curr1 and curr2:

            if curr1.val <= curr2.val:
                dummy.next = ListNode(curr1.val, None)
                curr1 = curr1.next

            else:
                dummy.next = ListNode(curr2.val, None)
                curr2 = curr2.next

            dummy = dummy.next

        dummy.next = curr1 or curr2

        return start.next
            









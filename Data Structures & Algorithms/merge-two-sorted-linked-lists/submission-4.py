import heapq

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        min_heap = []

        curr1 = list1
        curr2 = list2

        while curr1 or curr2:

            if curr1:
                heapq.heappush(min_heap, curr1.val)
                curr1 = curr1.next

            if curr2:
                heapq.heappush(min_heap, curr2.val)
                curr2 = curr2.next

        dummy = ListNode(0, None)
        start = dummy

        while min_heap:

            dummy.next = ListNode(heapq.heappop(min_heap), None)
            dummy = dummy.next

        return start.next









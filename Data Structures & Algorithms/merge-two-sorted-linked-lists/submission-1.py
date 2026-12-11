# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        ans = ListNode(0, None)
        dummy = ans

        curr1 = list1
        curr2 = list2

        if not list1:
            return list2

        if not list2:
            return list1

        while curr1 or curr2:

            if not curr2 or (curr1 and curr1.val <= curr2.val):

                dummy.next = curr1
                dummy = dummy.next
                curr1 = curr1.next

            else:

                dummy.next = curr2
                dummy = dummy.next
                curr2 = curr2.next

        return ans.next
        
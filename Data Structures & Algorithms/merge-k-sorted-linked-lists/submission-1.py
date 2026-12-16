# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergelists(self, l1, l2):

            dummy = ListNode()
            start = dummy

            curr1 = l1
            curr2 = l2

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

    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        if not lists or len(lists) == 0:
            return None

        while len(lists) > 1:
            
            merged_lists = []

            for i in range(0, len(lists), 2):

                l1 = lists[i]
                l2 = lists[i+1] if i+1 < len(lists) else None

                merged_lists.append(self.mergelists(l1, l2))

            lists = merged_lists

        return lists[0]








        
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        nums = []

        for sublist in lists:

            current = sublist
            while current:
                nums.append(current.val)
                current = current.next

        nums = sorted(nums)

        dummy = ListNode(0, None)
        start = dummy

        for num in nums:

            node = ListNode(num, None)
            dummy.next = node
            dummy = dummy.next

        return start.next
        
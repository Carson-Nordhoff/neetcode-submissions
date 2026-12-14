# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        vals = []

        current = head

        while current:
            vals.append(current.val)
            current = current.next

        left, right = 0, len(vals)-1
        take_left = True

        current = head
        while current:
            if take_left:
                current.val = vals[left]
                left += 1

            else:
                current.val = vals[right]
                right -= 1

            take_left = not take_left
            current = current.next


        
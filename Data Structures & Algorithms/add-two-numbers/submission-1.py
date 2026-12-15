# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        def reverse_list(head, prev=None):

            current = head
            
            while current:
                temp = current.next
                current.next = prev
                prev = current
                current = temp

            return prev

        def extract_num(head, prev=None):

            num = 0
            current = reverse_list(head, prev)
            while current:
                num = num * 10 + current.val
                current = current.next

            return num

        num_one = extract_num(l1, None)
        num_two = extract_num(l2, None)

        ans = num_one + num_two

        if ans == 0:
            return ListNode(0, None)

        start = ListNode(0, None)
        dummy = start
        while ans:

            digit = ans % 10
            ans = ans // 10
            
            start.next = ListNode(digit, None)
            start = start.next

        return dummy.next
        
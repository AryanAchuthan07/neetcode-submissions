# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        def calculate_val(node):
            if not node:
                return 0

            total = 0
            multiplier = 1

            while node:
                total += node.val * multiplier
                multiplier *= 10
                node = node.next

            return total

        n = calculate_val(l1) + calculate_val(l2)

        head = ListNode(n%10)
        copy = head
        n = int(n//10)

        while n != 0:
            copy.next = ListNode(n%10)
            n = int(n//10)
            copy = copy.next

        return head
            
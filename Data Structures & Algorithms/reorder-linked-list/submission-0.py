# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        lst = []
        copy = head
        while copy:
            lst.append(copy)
            copy = copy.next

        copy = head
        subtract = True
        value = 0
        count = len(lst)

        while count > 1:
            count -= 1
            value *= -1
            if subtract:
                value -= 1
            subtract = not subtract
            
            copy.next = lst[value]
            copy = copy.next

        copy.next = None
            
            



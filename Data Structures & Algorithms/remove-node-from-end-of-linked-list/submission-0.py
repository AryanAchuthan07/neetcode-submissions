# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head.next == None:
            return None

        lst = []
        copy = head
        while copy:
            lst.append(copy)
            copy = copy.next
        
        if len(lst) == n:
            head = head.next
        elif n == 0:
            lst[-2].next = None
        else:
            lst[len(lst)-n-1].next = lst[len(lst)-n].next

        return head

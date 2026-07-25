"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        map = {None: None}

        copy = head
        while copy:
            map[copy] = Node(copy.val)
            copy = copy.next

        node = map[head]
        node.next = map[head.next]
        node.random = map[head.random]
        copy = node.next
        head = head.next

        while copy:
            copy.random = map[head.random]
            copy.next = map[head.next]
            copy = copy.next
            head = head.next

        return node
        

        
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
        copies={}
        cur=head
        while cur is not None:
            copies[cur]=Node(cur.val)
            cur=cur.next
        cur=head
        while cur is not None:
            copies[cur].next=copies.get(cur.next)
            copies[cur].random=copies.get(cur.random)
            cur=cur.next
        return copies.get(head)
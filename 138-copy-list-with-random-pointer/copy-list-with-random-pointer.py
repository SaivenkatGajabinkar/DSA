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
        temp=head
        while temp is not None:
            copiedNum=Node(temp.val)
            copiedNum.next=temp.next
            temp.next=copiedNum
            temp=temp.next.next
        temp=head
        while temp is not None:
            copiednum=temp.next
            if temp.random:
                copiednum.random=temp.random.next
            else:
                copiednum.random=None
            temp=temp.next.next
        dummyNode=Node(-1)
        temp=head
        res=dummyNode
        while temp is not None:
            res.next=temp.next
            temp.next=temp.next.next
            res=res.next
            temp=temp.next
        return dummyNode.next
            
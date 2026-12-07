# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None or head.next is None:
            return head
        temp=head
        dup=head
        counter=0
        while temp.next is not None:
            counter+=1
            temp=temp.next
        counter+=1
        temp.next=head
        k=k%counter
        position=counter-k
        while position>1:
            position-=1
            dup=dup.next
        head=dup.next
        dup.next=None
        return head

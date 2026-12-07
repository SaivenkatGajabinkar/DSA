# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        arr=[]
        temp=head
        while temp is not None:
            arr.append(temp.val)
            temp=temp.next
        arr.sort()
        dummyNode=ListNode(-1)
        temp=dummyNode
        for i in range(len(arr)):
            newnode=ListNode(arr[i])
            temp.next=newnode
            temp=newnode
        return dummyNode.next
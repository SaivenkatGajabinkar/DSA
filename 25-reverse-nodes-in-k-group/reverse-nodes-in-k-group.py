class Solution:
    def kthNode(self, head, k):
        temp = head
        while temp is not None and k > 1:
            k -= 1
            temp = temp.next
        return temp

    def reverseLinkedList(self, head):
        prev = None
        curr = head

        while curr is not None:
            front = curr.next
            curr.next = prev
            prev = curr
            curr = front

        return prev

    def reverseKGroup(self, head, k):
        temp = head
        prevEle = None

        while temp is not None:

            kthNode = self.kthNode(temp, k)

            if kthNode is None:
                if prevEle:
                    prevEle.next = temp
                break

            nextNode = kthNode.next
            kthNode.next = None

            self.reverseLinkedList(temp)

            if temp == head:
                head = kthNode
            else:
                prevEle.next = kthNode

            prevEle = temp
            temp = nextNode

        return head

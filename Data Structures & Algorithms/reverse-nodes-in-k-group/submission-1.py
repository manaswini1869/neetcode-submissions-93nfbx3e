# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        dummy = ListNode(0, head)
        gprev = dummy

        while True:
            kth = self.getK(gprev,k)
            if not kth: 
                break
            
            gn = kth.next

            prev, curr = kth.next, gprev.next

            while curr != gn:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp
            
            tmp = gprev.next
            gprev.next = kth
            gprev = tmp
        return dummy.next


    def getK(self, curr, k):
        while curr and k:
            curr = curr.next
            k -= 1
        return curr






        
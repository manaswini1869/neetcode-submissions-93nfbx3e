# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        n = len(lists)

        if not n:
            return ListNode().next

        ans = ListNode()
        ans = lists.pop()

        while lists:
            curr = lists.pop()
            ans = self.merge(ans, curr)

        return ans
    
    def merge(self, a, b):
        t = res = ListNode(-1)
        while a and b:
            if a.val < b.val:
                res.next = a
                a = a.next
            else:
                res.next = b
                b = b.next
            res = res.next
        if a:
            res.next = a
        if b:
            res.next = b
        return t.next

        
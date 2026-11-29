# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        new_head = slow.next
        slow.next = None

        prev = None
        while new_head:
            temp = new_head.next
            new_head.next = prev
            prev = new_head
            new_head = temp
        
        new_head = prev

        while new_head:
            temp = head.next
            temp2 = new_head.next

            head.next = new_head      # first -> second
            new_head.next = temp      # second -> old first.next

            head = temp               # advance first half
            new_head = temp2
            
        
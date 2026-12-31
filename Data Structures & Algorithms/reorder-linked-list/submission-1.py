# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        arr = []
        while head:
            arr.append(head)
            head = head.next

        head = ListNode()
        dummy = head

        for i in range(len(arr)):
            if i % 2 == 0:
                head.next = arr[i//2]
            else:
                head.next = arr[-i//2]
            head = head.next
            
        head.next = None

        head = dummy.next
        
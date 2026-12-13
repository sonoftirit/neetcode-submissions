# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
     # helper funtion
    def helper(self, prev, curr):
        if curr == None:
            return prev

        temp = curr.next
        curr.next = prev
        new_head = self.helper(curr, temp)
        return new_head
        
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # recursion solution
        return self.helper(None, head)

       

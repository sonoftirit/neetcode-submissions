# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        # find the count of the list 

        count = 0
        curr = head 
        while curr:
            curr = curr.next 
            count += 1 
        
        target = count - n

        prev = None 
        end = head
        for _ in range(target):   # what is _
            prev = end 
            end = end.next 
        
        if prev is None:
            return head.next 

        prev.next = end.next 
        return head

        
        

       
        
        
       

        
        
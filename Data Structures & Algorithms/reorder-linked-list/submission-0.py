# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # step1 base case if no node or one node or 2 node just return the list 
        if not head or  not head.next or not head.next.next: return 

        # step 2 find the middle and end of the list with slow and fast pointers 
        slow, fast = head, head 

        while fast and fast.next:
            slow = slow.next 
            fast = fast.next.next

        # step3 reverse the second half of the list 

        curr = slow.next   # start node of the second half of the list 
        slow.next = None   # break the first half from the second half 

        #now reverse the list (refer to the reverse linked list problem)
        prev = None 
        while curr:
            temp = curr.next
            curr.next = prev 
            prev = curr 
            curr = temp 
        
        # curr will go to None and prev will become the head of the new reversed list 
        back = prev    #rename for better understanding (start of the rigth list)
        front = head   #rename for better understanding (start of the left list)
        
        #step4 merge the two lists 
        while back:     #usally the right list is shorter so loop runs till we have nodes in right list 
            front_temp = front.next 
            back_temp = back.next
            front.next = back 
            back.next = front_temp
            front = front_temp
            back = back_temp

        # set two temp variables for the next elements of front_temp (beginning of the left list) and 
        # back_temp (beginning of the right list) than move the front pointer next to the back and 
        # back pointer to the front_temp, than update the front and back zikzak style 

        

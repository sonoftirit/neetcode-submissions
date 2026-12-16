import heapq
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        #solve this using min heap

        #step1 add the first elements of the LinkedLists(heads) to the lis, we need both the 
        # node val and the index of the linkedlist dont fotget to check if the node exists!
        min_heap = []

        for i, node in enumerate(lists):
            if node:
                heapq.heappush(min_heap, (node.val, i, node))
        
        #step2 create a dummy node and curr variable to build the linked list 

        D = ListNode()
        curr = D

        #step3 pop from minheap and add it to the linkedList while there are elements 

        while min_heap:
            val, i, node = heapq.heappop(min_heap)
            curr.next = node
            curr = node 
            if node.next:
                heapq.heappush(min_heap, (node.next.val, i, node.next))
        
        return D.next

        
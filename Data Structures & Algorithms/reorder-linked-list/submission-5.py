# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        if head is None:
            return None
        
        nodes = []
        cur = head
        
        while cur:
            nodes.append(cur)
            cur = cur.next

        n = len(nodes) - 1
        i = 0
        j = n
        k = 0
     
        while i < j:

            if k % 2 == 0:
                cur = nodes[i]
                cur.next = nodes[j]
                i += 1            
            else:
                cur = nodes[j]
                cur.next = nodes[i]
                j -= 1

            k += 1
        
        nodes[i].next = None

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        val = {}

        cur = head
        l = 0
        while cur:
            val[l] = cur
            l += 1
            if cur.next:
                cur = cur.next
            else:
                break
        
        cur = head
        for i in range(1,l):
            if i % 2 == 0:
                nxt = val[i // 2]
            else:
                nxt = val[l - 1 - i // 2]
            
            cur.next = nxt
            cur = nxt
        
        cur.next = None


            
        
        
        
        

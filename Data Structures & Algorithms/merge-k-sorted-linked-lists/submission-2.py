# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        node = []
        for list in lists:
            while list:
                node.append(list.val)
                list = list.next
        node.sort()
        res = ListNode(0)
        cur = res
        for node in node:
            cur.next = ListNode(node)
            cur = cur.next
        return res.next
        
        
                
            
        
        
        
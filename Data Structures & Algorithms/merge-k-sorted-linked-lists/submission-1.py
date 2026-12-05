# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # Create an empty list
        node = []

        # Visit every linked list
        for list in lists:

            # Traverse the linked list
            while list:

                # Store current value
                node.append(list.val)

                # Move to next node
                list = list.next

        # Sort all values
        node.sort()

        # Create dummy node
        res = ListNode(0)
        cur = res

        # Build new sorted linked list
        for value in node:

            cur.next = ListNode(value)
            cur = cur.next

        # Return actual linked list
        return res.next
        
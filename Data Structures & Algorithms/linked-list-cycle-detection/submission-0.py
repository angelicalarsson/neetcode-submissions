# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def hasCycle(self, node: Optional[ListNode]) -> bool:
        seen = set()

        while node:
            seen.add(node)
            if node.next in seen:
                return True
            node = node.next

        return False

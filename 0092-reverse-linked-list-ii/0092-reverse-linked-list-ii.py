

class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy

        # Move prev to the node just before position left
        for _ in range(left - 1):
            prev = prev.next

        curr = prev.next  # First node in the reversal range

        # Reverse by moving each next node to the front of the reversed section
        for _ in range(right - left):
            next_node = curr.next
            curr.next = next_node.next
            next_node.next = prev.next
            prev.next = next_node

        return dummy.next
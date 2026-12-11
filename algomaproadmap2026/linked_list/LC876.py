# Definition for singly-linked list.

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:

        # Number of nodes in the linked list
        length = 0

        # Position of the node currently being visited in the second pass (0 is the head)
        counter = 0

        # Traversal pointer. It holds a reference to one node, not a copy of the list
        current_node = head

        # First pass: nodes have no index, so count them by walking from head to the end
        while current_node:
            length += 1
            current_node = current_node.next

        # The middle node is length // 2 steps from the head
        # E.g. length 5 gives 2. For an even length this picks the second of the two middles
        middle_node_pos = length // 2

        # After the first pass current_node is None, so point it back at the head
        current_node = head

        # Second pass: runs length times, counter goes from 0 to length
        while counter < length:
            # Reached the middle position: store this node in head, which is returned at the end
            if counter == middle_node_pos:
                head = current_node
            # Otherwise step forward to the next node
            else:
                current_node = current_node.next

            counter += 1

        return head

# Time complexity: O(N), where N is the number of nodes
    # First pass visits each node once, doing O(1) work per node
    # Second pass runs N times, doing O(1) work per run
    # Total O(N) + O(N) = O(N)

# Space complexity: O(1)
    # Only a fixed number of variables are used (length, counter, middle_node_pos, current_node)
    # current_node and head hold references to existing nodes, so no new nodes are created

    
def build_list(values):
    dummy = ListNode()
    current = dummy
    for v in values:
        current.next = ListNode(v)
        current = current.next
    return dummy.next

def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    sol = Solution()
    head = build_list([1, 2, 3, 4, 5])
    result = sol.middleNode(head)
    print(to_list(result))  # expected: [3, 4, 5]

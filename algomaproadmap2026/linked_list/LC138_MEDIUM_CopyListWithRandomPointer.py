from typing import Optional

class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        # An empty list has nothing to copy
        if not head:
            return None

        old_to_new_dict = {}
        current = head

        # Pass 1: create a copy of every node (value only) and record which copy belongs to which original
        while current:
            node = Node(x= current.val)
            old_to_new_dict[current] = node
            current = current.next

        current = head

        # Pass 2: every copy now exists, so wire each copy's next and random to the copies of the nodes the original points to
        while current:
            new_node = old_to_new_dict[current]
            new_node.next = old_to_new_dict[current.next] if current.next else None
            new_node.random = old_to_new_dict[current.random] if current.random else None
            current = current.next

        return old_to_new_dict[head]

# Time complexity: O(N), where N is the number of nodes in the list
    # Pass 1 visits N nodes and does O(1) work per node
    # Pass 2 visits N nodes and does O(1) work per node (dictionary lookups are O(1))
    # Total = O(N) + O(N) = O(N)

# Space complexity: O(N), where N is the number of nodes in the list
    # old_to_new_dict holds N (original, copy) pairs -> O(N)
    # The N copied nodes are the required output, so they are not counted as extra space
    # A fixed number of variables -> O(1)
    # Total = O(N) + O(1) = O(N)



        
        
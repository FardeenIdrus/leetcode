# Definition for singly-linked list.

from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

         # Set of the node objects already visited. A node counts as visited only if that exact node is in the set, so another node with the same value is not treated as visited.
        visited_nodes = set()

        # Start at the head
        current_node = head

        # Keep going while current_node is an actual node. A node counts as True and None counts as False, so the loop stops when current_node is None, which means the tail has been passed.
        while current_node:
            
            # If the node we are currently at has already been visited (in visited_nodes), then a cycle exists, return True
            if current_node in visited_nodes:
                return True
        
            # If the node we are currently at has not been visited, add it to the visited_nodes set so that if it is visited again, we know a cycle exists
            else:
                visited_nodes.add(current_node)

                # Set the current node to the next node
                current_node = current_node.next


        return False

# Time taken -> 12 minutes. Not clean. Leave mistake tag empty -> there was no real mistake, but I just wasn't sure whether a set could be used. 
# Key idea: Traverse through the linked list adding all the visited nodes into a set. If a node being traversed, already exists in the set, this means that a cycle exists

# Set next redo date -> 2 weeeks from now 


# Time Complexity: O(N), where N is the number of nodes in the linked_list
    # The loop runs at most N + 1 times. Each node is visited once, and if a cycle exists, one node (the one the tail points back to) is reached a second time, which is when True is returned. -> O(N)
        # Each run of the while loop does O(1) work - look ups, adding to set, and assignments
    # Total = O(N) * O(1) = O(N)


# Space Complexity: O(N), where N is the number of nodes in the linked list
    # Every node in the list is added to visited_nodes once, because the loop walks the whole list before it stops: either off the end of the list (no cycle) or back to a node already in the set (cycle). So visited_nodes holds N nodes -> O(N)


        
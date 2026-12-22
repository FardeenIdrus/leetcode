# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:

        # Create a dummy node to start the merged list from. Without it, the first node needs extra steps: comparing the two heads before the loop, keeping the head in a separate variable,
        # and checking for an empty list. With it, every node, including the first, is attached the same way, and the head of the merged list is dummy_node.next
        dummy_node = ListNode()
        current_node = dummy_node

        # Keep going while both lists still have nodes. Each run compares the top node of each list and attaches the smaller one to the end of the merged list
        while list1 and list2:

            # list1's node is smaller, so it comes next in the merged list
            if list1.val < list2.val:
                # Attach list1's node to the end of the merged list
                current_node.next = list1
                # Move current_node to this node, so it is the last node of the merged list again, ready for the next attach
                current_node = list1
                # Move list1 forward, because its top node is now used
                list1 = list1.next

            # list2's node is smaller or equal, so do the same with list2
            else:
                current_node.next = list2
                current_node = list2
                list2 = list2.next

        # One list is empty now. The other list's remaining nodes are already sorted and all at least as large as the merged list, so attach them all at once
        current_node.next = list1 if list1 else list2

        # The dummy is not part of the result, so return the node after it
        return dummy_node.next

        
# Time Complexity: O(N + M), where N is the number of nodes in list1 and M is the number of nodes in list2
    # The while loop runs at most N+M -1 times, because each run attaches one node to the merged list and moves list1 or list 2 forward by one node, and the loop stops as soon as either list is empty
    # -> O(N+M)
    # Each run of the while loop does O(1) work and a few assignments -> O(1)
    # Attaching the remaining nodes of the non-empty list is one assignment -> O(1) 

# Space Complexity: O(1)
    # The nodes are relinked in place, so no new nodes are created apart from the single dummy node
    # The other variables take constant space -> O(1)
    # No extra data structures are used 

         


        
        
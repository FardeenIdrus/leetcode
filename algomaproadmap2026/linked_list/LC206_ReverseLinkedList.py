# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:


        current = head 
        # Initialise the previous_node to None, because the head has no previous node
        previous_node = None

        while current:
            # Save the next node, because when current.next is updated, the only reference to the original next node (before reversing) is lost. 
            # E.g) [1,2,3], 1 originally points to 2, but after reversing, 1 points to None, and if 2 is not saved, there is no more reference to it
            next_node = current.next
            
            # If the next node is None, it means we have reached the tail, and after reversing the linked list, the tail is the new head, so assign the original tail of the linked list as the 
            # head of the reversed linked list
            if next_node is None:
                head = current
            
            # Set the current node's next as the previous node (flipped)
            current.next = previous_node

            # Set the previous node as the current node, so that in the next run of the while loop, the new current node can point back to this node
            previous_node = current

            # Set the current node to the next_node to access the next node in the linked list
            current = next_node    

        return head

# Time Complexity: O(N)
    # The while loop runs N times (starting from the head), because each run of the while loop updates the current node to the next node, moving current 1 step closer to the tail in each run, so
    # each node is accessed once, when that node is set to current -> O(N), where N is the number of nodes in the linked list
        # Each run of the while loop does O(1) work (assignments)
    # Total = O(N) * O(1) = O(N)
    
    # Total = O(N)

# Space Complexity: O(1)
    # current, previous_node, next_node take constant space in memory -> O(1)
    # No extra data structures are used 



        
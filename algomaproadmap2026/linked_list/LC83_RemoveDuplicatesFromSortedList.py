# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:

        # Set the current node as the head as we start traversing the linked list from the head
        curr = head

        # Traverse through the linked list while it is not empty, and we are not at the tail
        while curr and curr.next is not None:
            # If the current node has the same value as the next node, set the current node's next, as the node after the duplicate (the duplicate gets unlinked)
            if curr.val == curr.next.val:
                curr.next = curr.next.next

            # Set the current node to the next node to check for the next duplicate
            else:
                curr = curr.next

    
        return head

# Time Complexity: O(N), where N is the number of nodes
    #The while loop runs at most N - 1 times, because each run either unlinks one node or moves the current node forward by one node -> O(N)
        #Each run of the while loop does O(1) work: it compares the current node's value with the next node's value, then either updates the current node's next reference to skip the duplicate, or moves the current node to the next node -> O(1)
    #Total = O(N) * O(1) = O(N)


# Space Complexity: O(1)
    # curr is a variable that takes constant space in memory 
    # No extra data structures are used

        

        
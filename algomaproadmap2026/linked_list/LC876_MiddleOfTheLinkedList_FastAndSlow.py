# Definition for singly-linked list.

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        
        # Both pointers start at the head, slow moves 1 node per step, fast moves 2 nodes per step
        slow = head
        fast = head
        
        # fast reaches the end first, so stop when it runs out of nodes
        # fast must be checked first: if it is None, fast.next would raise an error
        # fast.next must be checked too: if it is None, fast.next.next would raise an error
        while fast and fast.next:
            fast = fast.next.next 
            slow = slow.next
            
         # fast has moved twice as far as slow, so when fast reaches the end, slow is at the middle
        # For an even length, this returns the second of the two middle nodes
        return slow
                
# Time Complexity: O(N), where N is the number of nodes in the linked list
    # The while loop runs N//2 times. 
        # Each run of the while loop moves the fast pointer 2 nodes forward, which reduces the number of runs 
        # from N to N//2.
        # Each run of the while loop does O(1) work -> updates the reference to which node is currently being accessed
        # Total = O(N//2) -> O(N)
        
# Space complexity: O(1)
    # Only a fixed number of variables are used (fast and slow) -> O(1)
    
    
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


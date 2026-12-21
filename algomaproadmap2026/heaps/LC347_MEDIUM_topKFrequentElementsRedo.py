from collections import defaultdict
import heapq 

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        # Initialise a min-heap where the root node stores the integer with the smallest frequency
        # We use a min-heap so the root is always the least frequent of the k integers kept so far
        # That root is the weakest candidate, so it is the one to evict when a more frequent integer arrives, and reading it is O(1)

        min_heap = []
        
    
        # Initialise a list to store the top k most frequent element
        res = [] 

        count_dict = defaultdict(int)

        # Iterate through the input list to get the frequencyh of each integer 
        for num in nums:
            count_dict[num] +=1

        # Iterate through each key value pair in count_dict and build up the min-heap
        for value, freq in count_dict.items():
            # If the heap has less than k elements, add the integer and its frequency to the min heap
            if len(min_heap) < k:
                heapq.heappush(min_heap, (freq, value))
            
            else:
                # Otherwise, compare the frequency of the integer being looked at with the frequency of the integer at the root
                # of the min-heap. If the integer being looked at, has a larger frequency than the integer at the root, remove
                # the root, and add the new integer into the heap - this ensures that the heap stores at most k tuples
                heapq.heappushpop(min_heap, (freq,value))
            
        for number in min_heap:
            res.append(number[1])


        return res

# Time Complexity:
# n = number of elements in nums, m = number of distinct elements in nums, k = number of elements to return 
    # Build the dictionary: loop over n elements, O(1) each -> O(n)
    # Loop over m dictionary items, one heap push or pushpop each, O(log k) per operation -> O(m log k)
    # Build res from the heap: at most k elements, O(1) each -> O(k)
    # Total = O(n) + O(m log k) + O(k) = O(n + m log k), since k<=m 

# Space Complexity: 
    # m = number of distinct elements in nums, k = number of elements to return
    # (k <= m)
    # Dictionary : O(m)
    # min_heap: at most k elements -> O(k)
    # res: at most k elements -> O(k)
    # Total: O(m) + O(k) + O(k) = O(m), since k <= m 


        
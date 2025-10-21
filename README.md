# This is my implementation of the min-max heap data structure, 
# which provides O(1) finding and O(logN) removal. It's
# helpful to locate min and max, insert, and remove, but not for  
# searching the whole data set or otherwise maniputating data. 

# The information is stored in Nodes in key-data pairs. The keys determine the 
# order in which the data is organized. The actual data structure is implemented
# as an array, which allows for space saving (no pointers). 
# The order of the keys in the array is what is unique about a min-max heap. 

# In theory, min-max heaps are complete binary trees. The root of the tree is  
# the smallest key. Then, each node on an odd level contains the biggest key in  
# the subtree starting at that node, and each node on an even level contains the 
# smallest key in the subtree starting at that node. 

# In summary: max levels are odd, min levels are even. Tree starts at 0: even. 

# Implemented as an array, the nodes can be accessed as follows:
# In array[0...n-1], the ith location in the array corresponds to the node
# located at (log2(i) - 1) in the heap. # Min-Max-Heap

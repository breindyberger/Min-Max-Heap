import random
import pytest
import math
from operator import itemgetter, attrgetter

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
# located at (log2(i) - 1) in the heap. 

# "I hereby certify that this program is solely the result of my own work and is 
# in compliance with the Academic Integrity policy of the course syllabus and 
# the academic integrity policy of the CS department.”

# This is the Node class. It creates key, data pairs to be stored in the heap. 
class Node(object):
    def __init__(self, k, d):
        self.key  = k
        self.data = d
        
    def __str__(self): 
        return "(" + str(self.key) + "," + repr(self.data) + ")"
 
# This is the heap class:   
class MinMaxHeap(object):
    
    def __init__(self, size):
        # heap is stored in array. initialize empty array and index. 
        self.__arr = [None] * size
        
        # nElems is the way we determine how many items there are in the 
        # heap, and correspondingly, whether a certain node exists. 
        self.__nElems = 0
        
    def __len__(self):
        return self.__nElems    
    
    # This function tests whether insert makes min-max heaps
    # or just random arrays. 
    def isItAHeap(self):
        
        # tests all even levels to ensure that it is smallest of subheap
        # rooted at that Node, and all odd levels ensuring it's the biggest. 
        
        index = 0
        # while index exists in the heap, 
        while index < self.__nElems:
            # compute indices of children and grandchildren.           
            leftChild = (2*index + 1)
            rightChild = (2*index + 2)
            ll = (leftChild * 2) + 1 
            lr = (leftChild*2) + 2
            rl = (rightChild * 2) + 1 
            rr = (rightChild*2) + 2   
            # array of all offspring with misleading name:
            grandchildren = [leftChild, rightChild, ll, lr, rl, rr]
            
            for item in grandchildren:
                
                #if item exists, 
                if item < self.__nElems:
                    
                    # if index is on a min level,
                    if self.__minLevel(index):
                        # item can't be smaller than its grandparent:
                    
                        if self.__arr[index].key > self.__arr[item].key:
                            return False
                        
                    # else, if index is on a max level,
                    else: 
                        # item can't be larger than it's grandparent. 
                        if self.__arr[index].key < self.__arr[item].key:
                            return False
                        
            # move on to the next index          
            index += 1
            
        return True
    
###############################################################################
# INTERNAL METHODS

    # This is the trickle down function called in remove. 
    # It reorders the array so that it will retain the heap property. 
    # It functions by calling the real reordering functions below. 
    def __trickleDown(self, cur = 0):
        # if cur is on a min level:
        if self.__minLevel(cur):
            self.__trickleDownMin(cur)
        else:
            self.__trickleDownMax(cur)
    
    # This is the trickle-dowm function for an element on a min level, which
    # should be the smallest value in the subtree that is rooted there. 
    # The function looks for the smallest child or grandchild of the "root"
    # and compares it to the "root" so that root is always smallest. 
    
    def __trickleDownMin(self, cur):
        # if cur has children: 
        if self.__hasChildren(cur):
            
            # compute indices of children and grandchildren:           
            leftChild = 2 * cur + 1
            rightChild =  2 * cur + 2
            llgc = (leftChild * 2) + 1 
            lrgc = (leftChild*2) + 2
            rlgc = (rightChild * 2) + 1 
            rrgc = (rightChild*2) + 2 
            
            # m: = index of the smallest child or grandchild of cur
            # perform swaps if any child or grandchild is smaller than index. 
            
            m = cur
            for index in [leftChild, rightChild, lrgc, llgc, rlgc, rrgc]:
                
                # get node of each child and compare its key with m's:
                if index < self.__nElems:
                    node = self.__arr[index]
                    
                    if node.key < self.__arr[m].key:
                        # update m
                        m = index
                    
            # if m is a grandchild of cur:
            if m in [lrgc, llgc, rlgc, rrgc]:
                
                # swap m and cur
                self.__arr[m], self.__arr[cur] = \
                    self.__arr[cur], self.__arr[m]
                    
                # if m is now bigger than its parent: swap m and parent(m)
                if self.__arr[m].key > self.__arr[self.__parent(m)].key:
                    self.__arr[m], self.__arr[self.__parent(m)] = \
                        self.__arr[self.__parent(m)], self.__arr[m]
                        
                # recursion: 
                self.__trickleDown(m)
                    
            # in the other case, if smallest is a child of cur, just swap them:     
            elif self.__arr[m].key < self.__arr[cur].key:
                self.__arr[m], self.__arr[cur] = self.__arr[cur], self.__arr[m]
            
    def __trickleDownMax(self, cur):
        # if cur has children: 
        if self.__hasChildren(cur):
            
       # compute indices of children and grandchildren:           
            leftChild = 2 * cur + 1
            rightChild = 2 * cur + 2
            llgc = (leftChild * 2) + 1 
            lrgc = (leftChild * 2) + 2
            rlgc = (rightChild * 2) + 1 
            rrgc = (rightChild * 2) + 2 
            
            # m: = index of the largest child or grandchild of cur
            m = cur
            
            # for each child, get node and compare key with largest:
            for index in [leftChild, rightChild, lrgc, llgc, rlgc, rrgc]:
                
                if index < self.__nElems: 
                    node = self.__arr[index]
                    
                    if node.key > self.__arr[m].key:
                        # update m
                        m = index
                    
            # if m is a grandchild of cur:
            if m in [lrgc, llgc, rlgc, rrgc]:
                
                # swap m and cur so that cur holds largest
                self.__arr[m], self.__arr[cur] = \
                self.__arr[cur], self.__arr[m]
                
                # if m is now smaller than its parent
                if self.__arr[m].key < self.__arr[self.__parent(m)].key:
                    
                    # swap arr[m] and arr[parent(m)]
                    self.__arr[m], self.__arr[self.__parent(m)] =\
                    self.__arr[self.__parent(m)], self.__arr[m]
                    
                # recursion
                self.__trickleDown(m)
                    
            # Otherwise, if m is a child of cur and m is bigger: swap m, cur     
            elif self.__arr[m].key > self.__arr[cur].key:
                self.__arr[m], self.__arr[cur] = self.__arr[cur], self.__arr[m]
          
          
          
    # This is the trickle-up function called in Insert. It works by calling 
    # helper functions trickle-up min and max. The algorithm 
    # reorders the array so that it will maintain the mmheap property. 
    # It takes the index of the new key and compares it to its parent, 
    # swaps if a swap is necessary, and then calls itself on the parent. 
            
    def __trickleUp(self, cur):
        parent = self.__parent(cur)
        
        # if cur is not the root:
        if cur != 0:
            
            # if cur is on a min level, it should be smaller than parent:
            if self.__minLevel(cur):
        
                # if cur is bigger than its parent, swap cur and parent
                if self.__arr[cur].key > self.__arr[parent].key: 
                    
                    self.__arr[cur], self.__arr[parent] = \
                    self.__arr[parent], self.__arr[cur]
                    
                    # recursion: trickle up from the parent. 
                    self.__trickleUpMax(parent)
                
                else:
                    self.__trickleUpMin(cur)
                    
            # else, if cur is on a max level, it should be bigger than parent:      
            else:
                
                # if cur is less than parent, swap current and parent
                if self.__arr[cur].key < self.__arr[parent].key:
                    
                    self.__arr[cur], self.__arr[parent] = \
                    self.__arr[parent], self.__arr[cur]
                    
                    # recursion: trickle up from the parent.                    
                    self.__trickleUpMin(parent)
                    
                else:
                    self.__trickleUpMax(cur) 
        
                    
    # This is the trickle-up min function. It compares cur to the most recent
    # min-level key, and if cur is smaller it swaps them. Then it calls itself
    # on the grandparent to continue trickling up. 
    
    def __trickleUpMin(self, cur):
        # function refers to parents and grandparents:
        parent = self.__parent(cur)
        grandparent = self.__parent(parent)
        
        # if cur has a grandparent and it's bigger than cur:
        if grandparent >= 0: # FIXED BUG 
            if self.__arr[grandparent].key > self.__arr[cur].key:
                
                #swap
                self.__arr[cur], self.__arr[grandparent] = \
                    self.__arr[grandparent], self.__arr[cur]
                
                # recursively call function on grandparent
                self.__trickleUp(grandparent)
                
    # This is the trickle-up max function. It compares cur to the most recent
    # max-level key, and if cur is bigger it swaps them. Then it calls itself
    # on the grandparent to continue trickling up. 
    
    def __trickleUpMax(self, cur):
        parent = self.__parent(cur)       
        grandparent = self.__parent(parent)
        
        #if cur has a grandparent and arr[cur] > arr[grandparent]:
        if grandparent >= 0:
            if self.__arr[grandparent].key < self.__arr[cur].key:
                
                #swap
                self.__arr[cur], self.__arr[grandparent] = \
                self.__arr[grandparent], self.__arr[cur]
                
                # recursively call function on grandparent
                self.__trickleUp(grandparent)    
                
                
    # Internal method that determines whether item has children. 
    def __hasChildren(self, index): 
        return  (index*2) + 1 < self.__nElems

    # Internal method that finds index of parent   
    def __parent(self, index):
        return (index - 1) // 2
        
    # Internal method determines if a given index is on an even or odd level. 
    def __minLevel(self, index):
        if index == 0: return True
        
        else: 
            # level is log base 2 without the tailing decimal. 
            level = int(math.log2(index+1))
            
            # return whether level is odd or even: 
            return (level % 2 == 0)  
        
    # helper function utilized in removeMax. Same idea as findMax below.       
    def __findMaxLoc(self):
        # if there is a max: 
        if self.__nElems == 0 : return None
        
        # if there is 0 or 1 on level 1, max is obvious:
        if self.__nElems == 1: return 0
        if self.__nElems == 2: return 1
        
        # else, max is larger of two elements on level 1
        else: 
            left = self.__arr[1]
            right = self.__arr[2]
            if left.key > right.key: 
                return 1
            else: return 2          
    
###############################################################################
# USER METHODS  

    # Modifier method that inserts new key, data pairs: 
    # The insert function appends the new node to the end of the array, then
    # utilizes trickle-up to fix the broken heap. It returns true if successful 
    # and false if not. 
    def insert(self, k, d):
        
        # Fail if the heap is full:
        if self.__nElems == len(self.__arr): return False   
        
        # Place new node at end of heap & trickle it up:
        self.__arr[self.__nElems] = Node(k, d)
        self.__trickleUp(self.__nElems)
        
        # update index
        self.__nElems += 1
        
        return True    
    
    # accessor method to find min, which is always root. 
    def findMin(self):
        # if there is a root:
        if self.__nElems > 0:
            return self.__arr[0].key, self.__arr[0].data
        else: return None, None
    
    # Accessor method to find max. 
    # Max is the larger of two children in level 1, if they both exist. 
    # If there is only one element, it is the max. If there are 2, 2 is max. 
    def findMax(self):
        if self.__nElems > 0:
            if self.__nElems == 1: return self.findMin()
            if self.__nElems == 2: return self.__arr[1].key, self.__arr[1].data
            else: 
                left = self.__arr[1]
                right = self.__arr[2]
                ans = max(left.key, right.key)  
                if ans == left.key: 
                    return left.key, left.data
                else: return right.key, right.data
        else: return (None, None)
            
    # Modifier method to remove minimum.    
    # This is regular remove from heap class using fancy trickle down. It takes 
    # the last element of the heap and puts it at the root and then trickles it 
    # down to where it belongs. 
            
    def removeMin(self):
        # special case if heap is empty:
        if self.__nElems == 0: return (None, None)
        
        # save the key/data from the root node to return:
        root = self.__arr[0]
        
        # update number of elements: 
        self.__nElems -= 1       
        
        # Now place the last Node in the heap into the 
        # root location, and trickle it down. Delete last to keep gc friendly.
        self.__arr[0] = self.__arr[self.__nElems]
        self.__arr[self.__nElems] = None 
        self.__trickleDown(0)        
        
        # return saved information of old root
        return root.key, root.data          
    
    # Modifier method that removes the maximum element. 
    # Same as above, but instead of placing last element at root, replace max
    # with it. 
    def removeMax(self):
        # Special case: 
        if self.__nElems == 0 : return (None, None)
        
        else: 
            # Save k, d pair that is current maximum
            ans = self.findMax()
            
            # Find index of maximum
            maxLoc = self.__findMaxLoc()
            
            # Decrement nElems
            self.__nElems -=1
                
            # Now place the last Node in the heap into the 
            # max location and trickle it down. Delete last to keep gc friendly.
            self.__arr[maxLoc] = self.__arr[self.__nElems]
            self.__arr[self.__nElems] = None 
            self.__trickleDown(maxLoc)        
            
            # Return key, data pair stored in ans
            return ans        
              
    # Accessor method returns key data pairs in an array
    def getElements(self):
        ans = []
        for item in self.__arr:
            if item is not None:
                ans += [(item.key, item.data)]
        return ans
    
    # Accessor method returns array of just the keys in heap order
    def getKeys(self):
        ans = []
        for item in self.__arr:
            if item is not None:
                ans += [item.key]
        return ans
    
    # Prints out heap: 
    def displayHeap(self):
        print("heapArray: ", end="")
        for m in range(self.__nElems):
            print(str(self.__arr[m]) + " ", end="")
        print()
                    
             
        
############################################################################### 
# FAKE CLASS
# This is a fake class that imitates the behavior of MinMaxHeap for testing. 
class FakeMMH(object):
    
    def __init__(self, size):
        # heap will be a sorted array. To get the error because exceeds size,
        # attribute maxsize holds size of array in heap. 
        self.__ascend = []   
        self.maxsize = size
        self.__nElems = 0
        
    def __str__(self): return str(self.__ascend)
    
    def __len__(self): return self.__nElems
    
    # To insert, append each key, data pair to the list as a tuple. Then sort 
    # the list on the key attribute. 
    
    def insert(self, k, d): 
        # Fail if full: 
        if len(self.__ascend) == self.maxsize: 
            return False
        
        else:
            # Append, update nElems, sort. 
            self.__ascend += [(k,d)]
            self.__nElems +=1
            self.__ascend = sorted(self.__ascend, key = itemgetter(0))
            return True
        
    # returns key, data pair with smallest key. 
    # Not entirely duplicate friendly, but that doesn't matter. 
    # Key is the same. 
    def findMin(self):
        if len(self.__ascend) == 0:
            return (None, None)            
        return self.__ascend[0]
    
    # returns tuple with largest key            
    def findMax(self):
        if len(self.__ascend) == 0:
            return (None, None)            
        return self.__ascend[-1]
    
    # returns tuple with smallest key and deletes it           
    def removeMin(self):
        if len(self.__ascend) == 0:
            return (None, None)
        else: 
            m = self.__ascend[0]
            del self.__ascend[0]
            self.__nElems -=1
            return m
        
    # returns tuple with largest key and deletes it                  
    def removeMax(self):
        if len(self.__ascend) == 0:
            return (None, None)
        else: 
            m = self.__ascend[-1]
            del self.__ascend[-1]
            self.__nElems -=1
            return m 
    
    # returns list    
    def getElements(self):
        return self.__ascend
    
    def getKeys(self):
        ans = []
        for i in range(len(self.__ascend)):
            ans += [self.__ascend[i][0]]
        ans.sort()
        return ans
    
    # prints list
    def display(self):
        print("FakeArray: ", end = "")
        i = 0
        while i < len(self.__ascend): 
            print(self.__ascend[i], end = "")
            i += 1
        print()
        
###############################################################################
# PYTEST SUITE

# Function builds heap and fake heap of given size
# with matching random key, data pairs. 
def makeRandom(size):
    h, f = MinMaxHeap(size), FakeMMH(size)
    
    for i in range (size//2):
        k = random.randint(0, 1000)
        d = chr(random.randint(ord("A"), ord("A") + 26))
        h.insert(k, d)
        f.insert(k, d)
    return h, f

# BASIC TESTS

# tests whether a random heap is in fact a minMaxHeap:
def test_trickleUp():
    h, _ = makeRandom(100)
    assert h.isItAHeap() == True

  
def test_basic():
    # Make random. Is it a heap? 
    h, _ = makeRandom(100)
    assert h.isItAHeap() == True
    
    # Insert random. Is it still a heap? 
    for i in range(20):
        k = random.randint(0, 1000)
        d = chr(random.randint(ord("A"), ord("A") + 26))
        h.insert(k, d)
    assert h.isItAHeap() == True
    
    # Remove random. Is it still a heap? 
    for i in range(20):
        h.removeMin()
    assert h.isItAHeap() == True
    
    # Remove random. Is it still a heap? 
    for i in range(20):
        h.removeMax()
    assert h.isItAHeap() == True    
    
    
def test_OrderedInsert():
    # builds heap and fake heap:
    size = 10
    h, f = MinMaxHeap(size), FakeMMH(size)
    
    # inserts a bunch of keys in order. 
    for i in range(size):
        h.insert(i, chr(i))
        f.insert(i, chr(i))  
    
    # Are the keys the same?
    hKeys = sorted(h.getKeys())
    assert hKeys == f.getKeys()

def test_insert():
    # builds heap and fake heap: 
    size = 10
    h, f = MinMaxHeap(size), FakeMMH(size)
    assert h.isItAHeap() == True
    
    # Inserts random numbers:
    for i in range(size):
        key = random.randint(0, 100)
        h.insert(key, chr(i))
        f.insert(key, chr(i)) 
        
    # Is it still a heap? 
    assert h.isItAHeap() == True
    
    # Are the keys the same? 
    hKeys= sorted(h.getKeys())        
    assert hKeys == f.getKeys()

def test_removeMin():
    # Builds heap and fake heap. Removes mins. 
    size = 10
    h, f = makeRandom(size)
    
    # debug: 
    # print()
    # h.displayHeap()
    # f.display()
    
    m1 = h.removeMin()
    m2 = f.removeMin()
    
    # h.displayHeap()
    # f.display()    
    
    # Asserts removed keys are identical. 
    assert m1[0] == m2[0]
    
    # Assert they are still the same size: 
    assert len(h) == len(f)

def test_removeMax():
    # Builds heap and fake heap.     
    size = 10
    h, f = makeRandom(size)
    
    # Removes Maxes
    m1 = h.removeMax()
    m2 = f.removeMax()
 
    # Asserts removed keys are identical.     
    assert m1[0] == m2[0]
    
    # Assert they are still the same size: 
    assert len(h) == len(f)
    
def test_findMin():
    # Builds heap and fakeHeap. 
    size = 10
    h, f = makeRandom(size)
    
    # Finds Mins
    m1 = h.findMin()
    m2 = f.findMin()
    
    # Verify indenticality
    assert m1[0] == m2[0]
    
def test_findMax():
    size = 10
    h, f = makeRandom(size)

    m1 = h.findMax()
    m2 = f.findMax()
    
    assert m1[0] == m2[0]
    
# EMPTY TESTS       
def test_insertE():
    size = 0
    h, f = MinMaxHeap(size), FakeMMH(size)
    for i in range(size):
        key = random.randint(1, 100)        
        h.insert(key, chr(i))
        f.insert(key, chr(i))  
    hKeys = sorted(h.getKeys())
    assert hKeys == f.getKeys()   
def test_trickleUpE():
    h, _ = makeRandom(0)
    assert h.isItAHeap() == True        
def test_removeMinE():
    size = 0
    h, f = makeRandom(size)
    m1 = h.removeMin()
    m2 = f.removeMin()
    assert m1 == m2   
    assert len(h) == len(f)
def test_removeMaxE():
    size = 0
    h, f = makeRandom(size)
    m1 = h.removeMax()
    m2 = f.removeMax()
    assert m1 == m2  
    assert len(h) == len(f)
def test_findMinE():
    size = 0
    h, f = makeRandom(size)
    m1 = h.findMin()
    m2 = f.findMin()
    assert m1 == m2    
def test_findMaxE():
    size = 0
    h, f = makeRandom(size)
    m1 = h.findMax()
    m2 = f.findMax()
    assert m1 == m2
                    
# ONE TESTS
def test_insert1():
    size = 1
    h, f = MinMaxHeap(size), FakeMMH(size)
    for i in range(size):        
        key = random.randint(1, 100)
        h.insert(key, chr(i))
        f.insert(key, chr(i))  
    hKeys = sorted(h.getKeys())
    assert hKeys == f.getKeys()    
def test_trickleUp1():
    h, _ = makeRandom(1)
    assert h.isItAHeap() == True        
def test_removeMin1():
    size = 1
    h, f = makeRandom(size)
    m1 = h.removeMin()
    m2 = f.removeMin()
    assert m1 == m2    
    assert len(h) == len(f)
def test_removeMax1():
    size = 1
    h, f = makeRandom(size)
    m1 = h.removeMax()
    m2 = f.removeMax()
    assert m1 == m2    
    assert len(h) == len(f)
def test_findMin1():
    size = 1
    h, f = makeRandom(size)
    m1 = h.findMin()
    m2 = f.findMin()
    assert m1 == m2
def test_findMax1():
    size = 1
    h, f = makeRandom(size)
    m1 = h.findMax()
    m2 = f.findMax()
    assert m1 == m2
    
# TWO TESTS
def test_insert2():
    size = 2
    h, f = MinMaxHeap(size), FakeMMH(size)
    for i in range(size):
        key = random.randint(1, 100)
        h.insert(key, chr(i))
        f.insert(key, chr(i))  
    hKeys = h.getKeys()
    hElements = sorted(hKeys)    
    assert hKeys == f.getKeys() 
def test_trickleUp2():
    h, _ = makeRandom(2)
    assert h.isItAHeap() == True        
def test_removeMin2():
    size = 2
    h, f = makeRandom(size)
    m1 = h.removeMin()
    m2 = f.removeMin()
    assert m1[0] == m2[0] 
    assert len(h) == len(f)
def test_removeMax2():
    size = 2
    h, f = makeRandom(size)
    m1 = h.removeMax()
    m2 = f.removeMax()
    assert m1[0] == m2[0]  
    assert len(h) == len(f)
def test_findMin2():
    size = 2
    h, f = makeRandom(size)
    m1 = h.findMin()
    m2 = f.findMin()
    assert m1[0] == m2[0]   
def test_findMax2():
    size = 2
    h, f = makeRandom(size)
    m1 = h.findMax()
    m2 = f.findMax()
    assert m1[0] == m2[0]
    
def test_full():
    # Builds heap and fakeHeap and fills them up. 
    h, f = MinMaxHeap(10), FakeMMH(10)
    for i in range(10):
        h.insert(i, "data")
        f.insert(i, "data")
    
    # attempts to insert again. 
    k = h.insert(11, "data")
    l = f.insert(11, "data")
    
    # Assert that this fails. 
    assert k == l == False
    
    # Assert that len is maintained:
    assert len(h) == len(f)
    
def test_overfull():
    # Buld heap and fake heap and fill up. 
    h, f = MinMaxHeap(10), FakeMMH(10)
    
    for i in range(10):
        h.insert(i, "data")
        f.insert(i, "data")
        
    # try over and over to overfill: 
    for i in range(10, 20):
        k = h.insert(i, "data")
        l = f.insert(i, "data")
        
    # Assert that this still fails
    assert k == l == False
    
    # Assert that len is maintained:
    assert len(h) == len(f)  
    
def test_dups():
    # Build a heap and fake heap. 
    h, f = MinMaxHeap(20), FakeMMH(20)
    
    # insert two of every item. 
    for i in range(10):
        h.insert(i, "data")
        h.insert(i, "data")
        f.insert(i, "data")
        f.insert(i, "data")
        
    # test whether heap property is maintained:
    assert h.isItAHeap() == True
    
    # Do removals and test whether keys are the same: 
    j = h.removeMin()
    k = f.removeMin()
    assert j[0] == k[0]
    
    l = h.removeMax()
    m = f.removeMax()
    assert l[0] == m[0]
    
    # Asseert that heap property is maintained
    assert h.isItAHeap() == True
    
    # Assert that len is maintained:
    assert len(h) == len(f)
               
def test_identicals():
    # Build heap and fake heap of only one repeated k, d pair: 
    h, f = MinMaxHeap(20), FakeMMH(20)
    for i in range(10):
        h.insert(1, "data")
        f.insert(1, "data")
    
    # Assert that this qualifies as a heap. 
    assert h.isItAHeap() == True
    
    # do removals: 
    j = h.removeMin()
    k = f.removeMin()
    l = h.removeMax()
    m = f.removeMax()
    assert j == k == l == m
    assert h.isItAHeap() == True   
    assert len(h) == len(f)
               
# Test everything all at once:    
def test_tourture():
    # Do the test 300 times: 
    # Choose a size between 0 and 300 and make a heap and a fake heap. 
    for i in range(300):
        size = random.randint(0, 100)
        h, f = makeRandom(size)
        assert h.isItAHeap()
        # choose and perform the three modifier methods
        options = ["insert", "removeMin", "removeMax"]
        
        # Make 100 changes: 
        for j in range(100):
            
            # Choose a method:
            choice = random.choice(options)
            
            # If insert, insert
            if choice == "insert": 
                k = random.randint(0, 1000)
                d = chr(random.randint(ord("A"), ord("A") + 26))
                h.insert(k, d)
                f.insert(k, d)
                
            # if removeMin, remove min    
            elif choice == "removeMin":
                h.removeMin()
                f.removeMin()
                
            # If removeMax, remove max    
            elif choice == "removeMax":
                h.removeMax()
                f.removeMax()
                
        # Make sure it stays a heap each time:
        assert h.isItAHeap()
        
        # Make sure it has the right number of elements:     
        assert len(h.getElements()) == len(f.getElements())
        
        # Make sure all the keys are the same: 
        assert sorted(h.getKeys()) == f.getKeys()
    
def test_tourtureFind():
    # Tourture test for find: 
    
    # Make 300 heaps and fake heaps od random size. 
    for i in range(300):
        size = random.randint(0, 100)
        h, f = makeRandom(size)
        
        # Mess around with them: 
        for j in range(100): 
            options = ["insert", "removeMin", "removeMax"]
            choice = random.choice(options)
            
            if choice == "insert": 
                k = random.randint(0, 1000)
                d = chr(random.randint(ord("A"), ord("A") + 26))
                h.insert(k, d)
                f.insert(k, d)
            elif choice == "removeMin":
                h.removeMin()
                f.removeMin()
            elif choice == "removeMax":
                h.removeMax()
                f.removeMax()  
                
        # Now, find mins and maxes and assert that keys are the same: 
        m1 = h.findMin()
        m2 = f.findMin()
        assert m1[0] == m2[0]
        
        m3 = h.findMax()
        m4 = f.findMax()
        assert m3[0] == m4[0]
    
    
        
pytest.main(["-vv", "-s", "test_minMaxHeap.py"])       

def main():
    heap = MinMaxHeap(10)
    heap.insert(10, "ten")
    heap.insert(20, "twenty")
    heap.insert(5, "five")
    heap.insert(15, "fifteen")
    heap.insert(11, "ten")
    heap.insert(17, "ten")
    heap.insert(20, "ten")
    heap.insert(1, "ten")
    heap.insert(3, "ten")
    heap.insert(50, "ten")
    heap.insert(14, "ten")
    
    heap.displayHeap()  # Check if the heap order is correct
#main()
    

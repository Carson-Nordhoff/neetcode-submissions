class ListNode:

    def __init__(self, key, val):
        self.key, self.val = key, val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        
        self.capacity = capacity
        self.cache = {}
       
        # left is the LRU, right is the most recently used
        self.left, self.right = ListNode(0, 0), ListNode(0, 0)
        self.left.next, self.right.prev = self.right, self.left

    # remove node from list
    def remove(self, node: ListNode):
        
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev

    # insert node 
    def insert(self, node: ListNode):
        prev, nxt = self.right.prev, self.right
        prev.next = nxt.prev = node

        node.next, node.prev = nxt, prev


    def get(self, key: int) -> int:
        
        if key in self.cache:

            #update the node to the most recently used
            self.remove(self.cache[key])
            self.insert(self.cache[key])

            return self.cache[key].val
        return -1
        
    def put(self, key: int, value: int) -> None:

        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = ListNode(key, value)
        self.insert(self.cache[key])

        if len(self.cache) > self.capacity:

            # remove from the list and delete from LRU hashmap
            lru = self.left.next
            self.remove(lru)

            del self.cache[lru.key]


        
        

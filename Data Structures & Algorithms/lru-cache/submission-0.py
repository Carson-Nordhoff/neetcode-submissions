class LRUCache:

    def __init__(self, capacity: int):
        
        self.capacity = capacity
        self.cache = {}
        self.time = 0

    def get(self, key: int) -> int:
        
        if key in self.cache:
            self.cache[key] = [self.cache[key][0], self.time]
            self.time += 1
            return self.cache[key][0]
        return -1
        
    def put(self, key: int, value: int) -> None:

        if key not in self.cache and len(self.cache) == self.capacity:

            k = sorted(self.cache, key=lambda x: self.cache[x][1]) #sort keys by uses
            smallest = k[0] #the key with the least uses
            del self.cache[smallest]

            self.cache[key] = [value, self.time]

        if key not in self.cache:
            self.cache[key] = [value, self.time]

        else:
            self.cache[key] = [value, self.time]

        self.time += 1


        
        

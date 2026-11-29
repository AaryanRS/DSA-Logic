"""
Real-world use:
LRU Cache → Browser, app, and server caching.

A cache has limited space. We keep recently used items
and remove the least recently used item when full.

Hash Map → fast lookup
Doubly Linked List → maintain LRU ↔ MRU order
"""


class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}

        # Dummy nodes make adding/removing easier
        self.head = Node(None, None)  # LRU side
        self.tail = Node(None, None)  # MRU side

        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def add_to_mru(self, node):
        node.prev = self.tail.prev
        node.next = self.tail

        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key):
        if key not in self.cache:
            return -1

        node = self.cache[key]

        # Accessed → move to MRU
        self.remove(node)
        self.add_to_mru(node)

        return node.value

    def put(self, key, value):
        if key in self.cache:
            node = self.cache[key]
            node.value = value

            self.remove(node)
            self.add_to_mru(node)

            return

        node = Node(key, value)
        self.cache[key] = node
        self.add_to_mru(node)

        # Cache is full → remove LRU
        if len(self.cache) > self.capacity:
            lru = self.head.next

            self.remove(lru)
            del self.cache[lru.key]


cache = LRUCache(3)

cache.put("A", 100)
cache.put("B", 200)
cache.put("C", 300)

print(cache.get("A"))  # 100

cache.put("D", 400)

print(cache.get("B"))  # -1
print(cache.get("C"))  # 300
print(cache.get("A"))  # 100
print(cache.get("D"))  # 400
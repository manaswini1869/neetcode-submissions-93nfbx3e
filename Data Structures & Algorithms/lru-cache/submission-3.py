class Node:
    def __init__(self, key=-1, val=-1, ):
        self.val = val
        self.key = key
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.head = Node()
        self.tail = Node()
        self.size = capacity
        self.map = {}
        self.head.next = self.tail
        self.tail.prev = self.head

    def _add_front(self, node):

        temp = self.head.next
        node.next = temp
        temp.prev = node
        self.head.next = node
        node.prev = self.head

    def _remove(self, node):

        node.prev.next = node.next
        node.next.prev = node.prev


    def get(self, key: int) -> int:
        if key not in self.map:
            return -1
        
        node = self.map[key]
        self._remove(node)
        self._add_front(node)
        return node.val
        

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            node = self.map[key]
            node.val = value
            self._remove(node)
            self._add_front(node)
            return

        if len(self.map) == self.size:
            node = self.tail.prev
            self._remove(node)
            del self.map[node.key]

        node = Node(key, value)
        self._add_front(node)
        self.map[key] = node
        
        


        

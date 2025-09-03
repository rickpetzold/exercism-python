class EmptyListException(Exception):
    """Exception raised when linked list is empty.

    message: explanation of the behaviour
    """
    def __init__(self, message):
        self.message = message


class Node:
    def __init__(self, value, next = None):
        self._value = value
        self._next = next 
    
    def next(self):
        return self._next
    
    def value(self):
        return self._value
     
class LinkedList:
    def __init__(self, values=[]):
        self._head = None
        self._len = 0
        # directly iterate as values can thus be generic iterable
        for x in values:
            self.push(x)

    def __iter__(self):
        # return the value and pause function
        # generator function returns generator object that is an iterator with __iter__ and __next__
        cursor = self._head # do not consume LinkedList
        while cursor is not None:
            yield cursor.value()
            cursor = cursor.next()
        

    def __len__(self):
        return self._len

    def head(self):
        if self._head:
            return self._head
        else:
            raise EmptyListException("The list is empty.")
    

    def push(self, value):
        self._len += 1
        node = Node(value, self._head)
        self._head = node

    def pop(self):
        if self._head:
            self._len += -1
            value = self._head._value
            self._head = self._head._next
            return value
        else:
            raise EmptyListException("The list is empty.")

    def reversed(self):
        return reversed(list(self)) 

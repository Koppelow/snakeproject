from node import Node
from square import Square


class Snake: 

    def __init__(self) -> None:
        pass
        self._length = 0
        self.head = None 

    
    # add to length and place in the back of queue
    def add(self, square): 
        if square == None: 
            return

        node = Node(square)
        self._length += 1
        if self.head == None: 
            self.head = node
            print('added to snake')
            return 

        # if there is a head, replace
        h = self.head
        self.head = node
        self.head._next = h
        
        

    # removes from queue 
    def remove(self): 
        # create a temporary tracking node.
        temp = self.head
        if temp == None: 
            return 
        # ignore if the length of the snake is less than three
        if self._length < 4: 
            return 
        # find the tail
        while temp._next._next != None: 
            temp = temp._next
        # temp._next is now the last 
        temp._next = None 
        self._length -= 1 
        return 

    
    def find(self, square): 
        if self.head == None: 
            return False 
        loop = self.head
        while loop != None: 
            if loop._value == square: 
                return True
            loop = loop._next
        return False
    
    def findInBody(self, square):
        if self.head == None or self.head._next == None: 
            return False 
        loop = self.head._next
        while loop != None: 
            if loop._value == square: 
                return True
            loop = loop._next
        return False


    def squareIsHead(self, square): 
        return self.head._value == square


    def printSnake(self): 
        if self.head == None: 
            return 
        print(str(self.head._value._x) + ", " + str(self.head._value._y))
        while self.head._next != None: 
            print(str(self.head._next._value._x) + ", " + str(self.head._next._value._y))
            self.head = self.head._next
        print('size: ' + str(self._length))
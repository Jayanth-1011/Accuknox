class Rectangle:
    def __init__(self, length: int, width: int):
        self.length = length  
        self.width = width    
    
    def __iter__(self):
        # Yield length first
        yield {'length': self.length}
        # Then yield width
        yield {'width': self.width}

#example
rect = Rectangle(10, 5)

# Iterating
for dimension in rect:
    print(dimension)

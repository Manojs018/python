class Rectangle:
    def __init__(self, l, h):
        self.length = l
        self.height = h

    def area(self):
        return self.length * self.height
    
    def perimeter(self):
        return 2 * (self.length * self.height)
    
class cuboid(Rectangle):
    def __init__(self,b,l,h):
        self.breadth = b
        super().__init__(l,h)

    def volume(self):
        return self.length * self.height * self.breadth
    

c1 = cuboid(10,20,30) 
print("the volume is:",c1.volume())

        
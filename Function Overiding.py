import math

class Shape:
    def __init__(self,name):
        self.Name = name

    def area(self):
        pass

class Rectangle:

    def __init__(self,length,breadth):
        self.Length = length
        self.Breadth = breadth

    def area(self):

        return self.Length * self.Breadth
    
class Circle:

    def __init__(self,rad):
        self.Radius = rad

    def area(self):
        return math.pi * (self.Radius ** 2)
    
r1 = Circle(10)
print("Area is:",r1.area())
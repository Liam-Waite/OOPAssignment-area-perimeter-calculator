import math as m

class Shape:
    def area(self):
        raise NotImplementedError("You must override this method in a subclass")

    def perimeter(self):
        raise NotImplementedError("You must override this method in a subclass")
   


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return m.pi * self.radius ** 2
    
    def perimeter(self):
        return 2 * m.pi * self.radius 
    
class Ellipse(Shape):
    def __init__(self, a, b):
        self.a = a # semi-major axis
        self.b = b # semi-minor axis
    
    def area(self):
        return m.pi * self.a * self.b
    
    def perimeter(self):
        # Approximation using Ramanujan's formula
        h = ((self.a - self.b) ** 2) / ((self.a + self.b) ** 2)
        return m.pi * (self.a + self.b) * (1 + (3 * h) / (10 + m.sqrt(4 - 3 * h)))
    
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width
    
    def perimeter(self):
        return 2 * (self.length + self.width)   

class Triangle(Shape):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        s = self.perimeter() / 2
        return m.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))
    
    def perimeter(self):
        return self.a + self.b + self.c 

if __name__ == "__main__":
    circle = Circle(5)
    rectangle = Rectangle(4, 6)
    triangle = Triangle(3, 4, 5)
    ellipse = Ellipse(5, 3)

    shapes = [circle, rectangle, triangle, ellipse]

    for shape in shapes:
        print(f"{shape.__class__.__name__}:")
        print(f"  Area = {shape.area()}")
        print(f"  Perimeter = {shape.perimeter()}")
        print()




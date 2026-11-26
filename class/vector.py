from math import sqrt
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __eq__(self, other:object) -> bool:
        if isinstance(other, Vector):
            return (self.x == other.x) and (self.y == other.y)
        return NotImplemented

    def __add__(self, other: object) -> Vector:
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        return NotImplemented
    def __sub__(self, other: object) -> Vector:
        if isinstance(other, Vector):
            return Vector(self.x - other.x, self.y - other.y)
        return NotImplemented
    def __neg__(self):
        return Vector(-self.x, -self.y)
    
    def __mul__(self, other: object) -> Vector:
        if isinstance(other, (int, float)):
            return Vector(self.x * other, self.y * other)
        return NotImplemented
    
    def __rmul__(self, other: object) -> Vector:
        return self.__mul__(other)

    @property
    def length(self):
        return sqrt(self.x ** 2 + self.y ** 2)
    def __repr__(self):
        return f"{self.__class__.__name__}({self.x}, {self.y})"

v1 = Vector(2, 3)
v2 = Vector(3, 2)
print(v1 == v2)     # False
print(v1 != v2)     # True
print(v1 + v2)      # Vector(5, 5)
print(v2 + v1)      # Vector(5, 5)
print(v1 - v2)      # Vector(-1, 1)
print(v2 - v1)      # Vector(1, -1)
print(-v1)          # Vector(-2, -3)
print(-v2)          # Vector(-3, -2)
print(v1.length)    # 3.605551275463989
print(v2.length)    # 3.605551275463989
print(v1 * 3)       # Vector(6, 9)
print(3 * v1)       # Vector(6, 9)
print(v2 * 5.5)     # Vector(16.5, 11.0)
print(5.5 * v2)     # Vector(16.5, 11.0)
    

    

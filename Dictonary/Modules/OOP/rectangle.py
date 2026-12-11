class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"


width = float(input("Enter the width of the rectangle: "))
height = float(input("Enter the height of the rectangle: "))
rectangle1 = Rectangle(width, height)
print(f"Area of the rectangle: {rectangle1.area()}")
print(f"Perimeter of the rectangle: {rectangle1.perimeter()}")
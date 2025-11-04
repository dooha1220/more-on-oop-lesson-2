class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width


# ---- Main Program ----
length = float(input("Enter length of rectangle: "))
width = float(input("Enter width of rectangle: "))

rect = Rectangle(length, width)   # Creating object

area = rect.calculate_area()      # Calling method

print(f"The area of the rectangle is: {area}")

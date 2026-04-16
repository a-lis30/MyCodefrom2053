class Rectangle:
    
    def __init__(self, number, width = 0, height = 0):
        self.width = width
        self.height = height
        self.number = number

    def __str__(self):
        return f"Rectangle number {self.number} with dimesions: {self.width} x {self.height}" 

    def area(self):
        value = self.width * self.height
        return value
    
    def perimeter(self):
        p = 2*(self.width + self.height)
        return p

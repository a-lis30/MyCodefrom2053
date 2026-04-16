class Student:
    # __init__ method is like the constructor in Java
    # instance variales declared in the __init__ method are global and MUST
    # be refereced using self
    # self is like 'this' in Java
    def __init__(self, fname, lname, id, energy_level = 10):
    
        self.fname = fname
        self.lname = lname
        self.id = id
        self.energy_level = energy_level

    # __str__ is like the toString() method in Java
    # it is called when the object is printed
    # it's used for debugging purposes
    def __str__(self):
        return f"{self.lname} : {self.id}"
    
    def greeting(self):
        print(f"{self.fname} says hello!")
    
    def take_exam(self):
        self.energy_level -= 1

    def get_energy_level(self):
        return self.energy_level
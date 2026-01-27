class Animal:
    def __init__(self, name):
        self.name = name
        
class Chimpanzee(Animal):
    def role(self):
        print("The chimpanzee named", self.name, "is singing Araw-Gabi.")

class Gorilla(Chimpanzee):
    def role(self):
        print("The Gorilla named", self.name, "is dancing OPALIGHT")  
        
animal1 = Chimpanzee("Mong-Mong")
animal1.role()
animal2 = Gorilla("Ming-Ming")
animal2.role()
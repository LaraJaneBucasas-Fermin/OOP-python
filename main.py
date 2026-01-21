class Phone:
    def __init__(self, number):
        self.number = number
        
    def Call(self):
        print( f"{self.number} Making a Voice Call...")
        
        
class Camera:
    def __init__(self,megapixels,**kwargs):
        super().__init__(**kwargs) # passes to the next parent
        self.megapixels = megapixels
        
    def TakePhoto(self):
        print( f"Click! Photo:{self.megapixels}MP has been taken!")
        
class oldPhone:
    def __init__(self,number):
        self.number = number
        print("SmartPhone is ready!")
        
class SmartPhone(Phone,Camera):
    def __init__(self, number, megapixels):
        Phone.__init__(self, number)
        Camera.__init__(self, megapixels)
        print("SmartPhone is ready!")
        
print("--- SINGLE INHERITANCE ---")
p1 = Phone("123-456-7890")
p1.Call()

print("\n--- MULTIPLE INHERITANCE ---")
sp1 = SmartPhone("123-456-7890", 12)
sp1.Call()
sp1.TakePhoto()
        
        
class Customer:

    def __init__(self,Name,Phoneno):
        self.Name = Name
        self.Phoneno = Phoneno

    def get_Name(self):
        return self.Name
    
    def get_Phoneno(self):
        return self.Phoneno
    
    def set_phoneno(self,ph):
        self.Phoneno = ph

c1 = Customer("manoj",1234567890)

print("Name:",c1.get_Name())
print("PhoneNo:",c1.get_Phoneno())

c1.set_phoneno(3456789012)
print("")
print("Name:",c1.get_Name())
print("PhoneNo:",c1.get_Phoneno())  
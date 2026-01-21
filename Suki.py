class Cat:
    
    def __init__(self,name,age):
        self.Name = name
        self.Age = age

    def info(self):
        print("My name is" + self.Name + "age is" + str(self.Age))

    def Make_Sound(self):
        print('MEOW MEOW')

class dOG:
    
    def __init__(self,name,age):
        self.Name = name
        self.Age = age

    def info(self):
        print("My name is" + self.Name + "age is" + str(self.Age))

    def Make_Sound(self):
        print('BOW BOW')

def my_pet(pet):
    pet.info()
    pet.Make_Sound()

c1 = Cat('suki',5)
d1 = dOG('Bheema',7)

my_pet(c1)
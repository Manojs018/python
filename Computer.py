class Computer:

    def __init__(self,name,make,OS):
        self.Name = name
        self.Make = self.CPU(make)
        self.OS = self.Os(OS)

    def __str__(self):
        return 'name:' +self.Name + '\nmake:' +self.CPU.get_Make() + '\nos:' +self.OS.get_Name
    
    class CPU:

        def __init__(self,make):
            self.make = make

        def get_Make(self):
            return self.make
        
    class OS:
        def __init__(self,OS):
            self.OS = OS

        def get_name(self):
            return self.Name
        

c1 = Computer('PC101','INTEL','WINDOWS')

print(c1)
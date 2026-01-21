class Employee:
    employee_count = 101

    def __init__(self,name,designation,salary):
        self.name = name
        self.designation = designation
        self.salary = salary
        self.Eid = 'e' + str(Employee.employee_count)
        Employee.employee_count += 1

    def show_details(self):
        print('Name:',self.name)
        print('Designation:',self.designation)
        print('Eid:',self.Eid)
        print("Salary:",self.salary)

    def tatal_emp(cls):
        return cls.employee_count - 101
    

E1 = Employee('Manoj','BackBencher',8)
E2 = Employee('Manoj.s','BackBencher.2',800000)

E1.show_details()
print('')
E2.show_details()


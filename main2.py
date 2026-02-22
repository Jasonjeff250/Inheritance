#parent class
class Person:
    #constructor
    def __init__(self,name,id_number,address):
        self.name=name
        self.id_number=id_number
        self.address=address
    #method display details
    def display(self):
        print("\n Personal Details:")
        print("Name:",self.name)
        print("ID:",self.id_number)
        print("Address:",self.address)
#child class
class Employee(Person):
    #constructor
    def __init__(self, name, id_number, address,salary,post):
        super().__init__(name, id_number, address)
        #shows the properties inherited from parent class
        #child class attributes
        self.salary=salary
        self.post=post
#user input
print("Enter Employee Details:")
name=input("Enter Name:")
salary=input("Enter Salary:")
post=input("Enter Post:")
address=input("Enter Address:")
id_number=input("Enter ID_Number:")
#object 
emp=Employee(name,id_number,address,salary,post)
#object- execute the method display
emp.display()
    

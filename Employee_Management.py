class Employee():
    def __init__(self,name,emp_id,sal):
        self.name=name
        self.__emp_id=emp_id
        self.sal=sal

    def display(self):
        print("Emp ID:",self.__emp_id)
        print("Name:",self.name)

    def salary(self):
        print("Salary Of Employee",self.sal)

class Developer(Employee):
    def __init__(self,name,emp_id,sal,programming,bonus):
        self.prog=programming
        self.bonus=bonus
        super().__init__(name,emp_id,sal)
    def display(self):
        super().display()
        print("Programming Language",self.prog)
    def salary(self):
        print("salary:",self.salary+self.bonus)



class Manager(Developer):
    def __init__(self,name,emp_id,sal,programming,size,allowance):
        self.size=size
        self.allowance=allowance
        super().__init__(name,emp_id,sal,programming)

    def salary(self):
        print("Salary:",self.sal+self.allowance)

class Intern(Developer):
    def __init__(self,name,intern_id,stipend,programming,duration):
        self.intern_id=intern_id
        self.stipend=stipend
        self.duration=duration
        self.name=name
        self.programming=programming

    def display(self):
        print("intern id",self.intern_id)

use1=Developer("Arun","101","12334","python","200")
use1.display()
user2=Intern("Akash",123,5000,"java",6)
user2.display()
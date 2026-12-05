class Employee():
    def __init__(self,name,emp_id,sal):
        self.name=name
        self.__emp_id=emp_id
        self.__sal=sal

    def display(self):
        print("Emp ID:",self.__emp_id)
        print("Name:",self.name)

    def salary(self):
        print("Salary Of Employee",self.__sal)

    def return_salary(self):
        return self.__sal

class Developer(Employee):
    def __init__(self,name,emp_id,sal,programming,bonus):
        self.prog=programming
        self.__bonus=bonus
        super().__init__(name,emp_id,sal)
    def display(self):
        super().display()
        print("Programming Language",self.prog)

    def salary(self):
        total=self.return_salary()+self.__bonus
        print("salary:",total)



class Manager(Employee):
    def __init__(self,name,emp_id,sal,size,allowance):
        self.size=size
        self.__allowance=allowance
        super().__init__(name,emp_id,sal)

    def salary(self):
        total=self.return_salary()+self.__allowance
        print("Salary:",total)

class Intern(Employee):
    def __init__(self,name,intern_id,sal,programming,duration):
        self.duration=duration
        self.programming=programming
        super().__init__(name,intern_id,sal)


    def display(self):
        super().display()
        print("Programming:",self.programming)
        print("intern sal",self.return_salary())

use1=Developer("Arun","101","12334","python","200")
use1.display()

user2=Intern("Akash",123,5000,"java",6)
user2.display()
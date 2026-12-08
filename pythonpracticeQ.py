import emp_bonus
import datetime
import threading
from time import sleep
class employee:
    # emp_id=int(input("enter emp_id :"))
    # emp_name=input("enter emp name:")
    # emp_salary=input("enter salary:")
    def __init__(self,emp_id,name,salary):
        self.emp_id=emp_id
        self.name=name
        self.__salary=salary
        self.joining_date=datetime.date.today()
    def display(self):
        print("name :",self.name)
        print("id :",self.emp_id)
        print("joining date",self.joining_date)

    def print_salary(self):
        print("salary:",self.__salary)

    def set_salary(self,salary):
        self.__salary=salary

    def bonus_salary(self,salary):
        return emp_bonus.bonus(int(self.__salary))

    def salary_slip(self):
        print("---------salary slip ----------")
        print("name:",self.name)
        print("salary :",self.print_salary())
        print("id:",self.emp_id)
        print("joining date",self.joining_date)
        print("-------------------------------")
    
    


e1=employee(101,"shivam",10000)
t1=threading.Thread(target=e1.salary_slip())

sleep(2)
t1.start()
t1.join()
print("here is your salary slip")
# e1.salary_slip()

# print("bonus salary",e1.bonus_salary(e1.set_salary("50000")))
# e1.print_salary()
# e1.display()

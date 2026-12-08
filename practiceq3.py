# Create a class named Employee with the following attributes:

# Employee name

# Employee ID

# Department

# Salary


# class employee:
#     def __init__(self,e_name,e_id,e_department,e_salary):
#         self.e_name=e_name
#         self.e_id=e_id
#         self.e_department=e_department
#         self.e_salary=e_salary

#     def display(self):
#         print("employee name:",self.e_name)
#         print("employee id :",self.e_id)
#         print("employee department :",self.e_department)
#         print("employee salary :",self.e_salary)

# e1=employee("shivam",101,"IT","100000")
# e1.display()


# composition in python
# Composition means creating an object of one class inside another class.

# class engine:
#     def __init__(self):
#         pass

#     def engine_start(self):
#         print("engine starts")

# class car:
#     def __init__(self):
#         self.engine=engine()

#     def start(self):
#         self.engine.engine_start()
#         print("car started")

# c1=car()
# c1.start()


# # Delegation in Python
# # Delegation means one class gives the responsibility of performing a particular task to another class.

# # In simple words, instead of performing the task itself, one class asks another class to perform it.
        
# class calculate:
#     def addition(self,a,b):
#         return a+b

#     def substraction(self,a,b):
#         return a-b

# class perform:
#     def __init__(self):
#         self.calculate=calculate()

#     def calculate_sum(self,a,b):
#         return self.calculate.addition(a,b)


# p=perform()
# print(p.calculate_sum(2,4))


# practice quetion

# Create a Doctor class with doctor name and specialization.

# Create a method display_doctor() to display doctor details.

# Create a Hospital class that maintains a list of Doctor objects.

# Create an add_doctor() method to add doctors.

# Create a show_doctors() method that delegates the display task to each Doctor object.


# class doctor:
#     def __init__(self,name,specialization):
#         self.name=name
#         self.specialization=specialization

#     def display(self):
#         print("doctor name :",self.name)
#         print("specialization:",self.specialization)

# d1=doctor("sarthak","ayurveda")
# d2=doctor("prathmesh","cardiologist")
# d3=doctor("buva","nurosergan")
# d1.display()
# d2.display()

# class hospital:
#     def __init__(self):
#         self.doctors=[]

    

#     def add_doctor(self,doctor):
#         self.doctors.append(doctor)
#         # print("doctor added successfully")

#     def show_doctors(self):
#         print("-------------------")
#         for doctor in self.doctors:
#             doctor.display()
#             print("--------------------")

# h1=hospital()
# h1.add_doctor(d1)
# h1.add_doctor(d2)
# h1.add_doctor(d3)
# h1.show_doctors()


# Q1. MenuItem class
# 1. Create a class named MenuItem.
# 2. Store item name and item price using a constructor.
# 3. Create a method display_item() to display item details.
# Q2. Restaurant class
# 1. Create a class named Restaurant.
# 2. Maintain a list of MenuItem objects.
# 3. Create an add_item() method to add food items.
# 4. Create a show_menu() method that delegates the display task to each MenuItem object.
# 5. Create a calculate_total() method that calculates the total price of all menu items.

# class menuitem:
#     def __init__(self,i_name,i_price,):
#         self.i_name=i_name
#         self.i_price=i_price

#     def displayitem(self):
#         print("item_name:",self.i_name)
#         print("item_price",self.i_price)


# m1=menuitem("paneer",500)
# m2=menuitem("chiken",700)

# class restaurant:
#     def __init__(self):
#         self.items=[]

#     def add_items(self,item):
#         self.items.append(item)

#     def show_menu(self):
#         print("-----------------")
#         for item in self.items:
#             item.displayitem()
#             print("-----------------")

#     def calculate_total(self):
#         total_price=0
        
#         for item in self.items:
#             total_price+=item.i_price

#         return total_price
            

# r1=restaurant()
# r1.add_items(m1)
# r1.add_items(m2)
# r1.showlist()
# r1.show_menu()
# print(r1.calculate_total())


# Student class should contain name, roll number and marks.

# Create display_student() method.

# College class should maintain a list of Student objects.

# Create add_student() method.

# Create show_students() method using delegation.

# Create calculate_average() method to calculate the average marks of all students.

# Create find_topper() method to display the student who has the highest marks.

# class students:
#     def __init__(self,name,roll_no,marks):
#         self.name=name
#         self.roll_no=roll_no
#         self.marks=marks

#     def display_student(self):
#         print("student name:",self.name)
#         print("student roll_no:",self.roll_no)
#         print("student marks:",self.marks)

# s1=students("shivam",171,90)
# s2=students("ajay",200,70)


# class college:
#     def __init__(self):
#         self.students=[]

#     def add_students(self,student):
#         self.students.append(student)


#     def showstudents(self):
#         print("----------------------")
#         for studen in self.students:
#             studen.display_student()
#             print("------------------")

#     def calculate_avg(self):
#         total_marks=0
#         no_of_students=0
#         for student in self.students:
#             total_marks+=student.marks
#             no_of_students+=1
#         return total_marks/no_of_students

#     def topper(self):
#         class_topper=0
#         for student in self.students:
#             if student.marks>class_topper:
#                 class_topper=student.marks
#         return class_topper
        


# imcc=college()
# imcc.add_students(s1)
# imcc.add_students(s2)
# print(imcc.calculate_avg())
# print(imcc.topper())

# imcc.showstudents()    

import asyncio
import time

class printx:
    async def say(self):
        print("hello")

async def main():
    p1=printx()
    await asyncio.sleep(0.5)
    await p1.say()

asyncio.run(main())

    
    
        




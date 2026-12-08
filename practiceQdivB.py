import datetime
import threading
from time import sleep
class student :
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.__marks=marks
        self.admisssion_date=datetime.date.today()
    def getter(self):
        return self.__marks

    def setter(self,marks):
        try:
            if self.__marks>100 or self.__marks<0:
                raise ValueError("invalid marks")
        except ValueError as e:
            print("error",e)
        self.__marks=marks
        return marks

    def grade(self):
        if self.__marks>90:
            return "A"
        elif self.__marks>70:
            return "B"
        elif self.__marks>50:
            return "c"
        elif self.__marks>35:
            return "D"
        else:
            return "Fail"


class meritlist(student):
    def __init__(self,name,roll_no,marks):
        super().__init__(name,roll_no,marks)

    def result(self):
        return super().grade()

    def grade(self):
        if self.getter()>90:
            return "A+"
        elif self.getter()>70:
            return "B+"
        elif self.getter()>50:
            return "C+"
        elif self.getter()>35:
            return "D+"
        else:
            return "Fail"
    def report(self):
        print("-----------student report-------------")
        print("name:",self.name)
        print("grade:",self.grade())
        print("roll_no:",self.roll_no)
        print("marks:",self.getter())
       
        
        

m1=meritlist("shivam",171,78)
print(m1.grade())
t1=threading.Thread(target=m1.report())

t1.start()

sleep(4)

t1.join()

print("program ended")





class department:
    students=[]
    def __init__(self):
        self.students=[]
        

    def add_student(self,name):
        self.students.append(name)

    def dispaly(self):
        print( self.students)


d1=department()
d1.add_student("ajay")
d1.add_student("shivam")


d1.dispaly()
        
        
    


# Q1
s1=student("shivam",175,50)
# print(s1.setter(30))
print(s1.grade())
print(s1.name)
print(s1.roll_no) 

        
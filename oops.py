import grade
import datetime
import threading
class student:
    def __init__(self,roll_no,name,marks):
        self.roll_no=roll_no
        self.name=name
        self.__marks=marks
        self.admission_date=datetime.date.today()

    def display(self):
        print("name :",self.name)
        print("roll no:",self.roll_no)

    def get_marks(self):
        return self.__marks

    def set_marks(self,marks):
        self.__marks=marks

    def calculate_grade(self,marks):
        
        if marks >100 or marks<0:
            raise ValueError("marks must be in 0 to 100")
        return grade.grade(self.__marks)
        


    def report(self):
        print("_______student details________")
        print("name :",self.name)
        print("admission date:",self.admission_date)
        print("roll no:",self.roll_no)
        print("marks :",self.get_marks())
        print("grades:",self.calculate_grade(self.__marks))



       


s1=student(30,"shivam",20)
# # print("marks :",s1.get_marks())
# s1.set_marks(40)
# print("marks :",s1.get_marks())
# print("grades :",s1.calculate_grade(s1.set_marks(60)))
# # print(s1.__marks)
# s1.display()
t1=threading.Thread(target=s1.report())
t1.start()
t1.join()
print("program ended")


        
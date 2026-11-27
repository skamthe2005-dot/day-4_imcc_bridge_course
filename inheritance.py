class college:
    college_name="imcc"

class student(college):
    def __init__(self,s_name):
        self.s_name=s_name




s1=student("ajay")
print(s1.college_name)
print(s1.s_name)

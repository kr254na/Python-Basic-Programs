class Department:
    def __init__(self,name):
        self.dept_name=name
        self.courses=[]
    def add_course(self,course):
        self.courses.append(course)
        print(f"{course.course_name} added to the department")
    def enroll_student_in_course(self,student,course_name):
        for course in self.courses:
            if course.course_name==course_name:
                course.add_student(student)
                print(f"Student admitted to department {self.dept_name}")
                return
        print("Course not found in the department")
class Course:
    def __init__(self,course):
        self.course_name=course
        self.students=[]
    def add_student(self,student):
        student.enroll_in_course(self)
        self.students.append(student)
        print(f"Student admitted to course {self.course_name}")
class Student:
    def __init__(self,name):
        self.student_name=name
        self.enrolled_courses=[]
    def enroll_in_course(self,course):
        self.enrolled_courses.append(course)
        print(f"{self.student_name} enrolled in course")
s1=Student("Krishna")
c1=Course("DSA")
c2=Course("WebDev")
d1=Department("Computer Science")
d2=Department("Physics")
c3=Course("Robotics")
d1.add_course(c1)
d1.add_course(c2)
d1.enroll_student_in_course(s1,"DSA")
d1.enroll_student_in_course(s1,"WebDev")


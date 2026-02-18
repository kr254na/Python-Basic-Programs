class Student:
    def __init__(self,sid,name):
        self.sid=sid
        self.name=name
        self.enrolled_courses=[]
    def enroll_in_course(self,course):
        self.enrolled_courses.append(course)
class Course:
    def __init__(self,name,course_code):
        self.name=name
        self.course_code=course_code
        self.students=[]
    def add_student(self,student):
        self.students.append(student)
        student.enroll_in_course(self)
class Department:
    def __init__(self,name):
        self.name=name
        self.courses=[]
    def add_course(self,course):
        self.courses.append(course)
        print(f"Course {course.name} has been added to the {self.name} department.")
    def enroll_student_in_course(self,student,course_name):
        for course in self.courses:
            if course.name==course_name:
                course.add_student(student)
                print(f"{student.name} has been enrolled in {course_name} under {self.name} department.")
                return
        print(f"Course {course_name} not found in the {self.name} department")
student=Student(723048,"Krishna")
department=Department("Computer Science")
course1=Course("DSA",101)
course2=Course("WebDev",102)
department.add_course(course1)
department.add_course(course2)
department.enroll_student_in_course(student,"DSA")

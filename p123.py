class Person:
    def __init__(self,first_name,last_name):
        self.first_name=first_name
        self.last_name=last_name
    def get_first_name(self):
        return self.first_name
    def get_last_name(self):
        return self.last_name
class Employee(Person):
    def __init__(self,first_name,last_name,eid,job_title):
        super().__init__(first_name,last_name)
        self.eid=eid
        self.job_title=job_title
    def get_last_name(self):
        return f"{self.job_title} {self.last_name}"
    def get_id(self):
        return self.eid

employee=Employee("Krishna","Agarwal",723048,"Manager")
print(employee.get_id())
print(employee.get_first_name())
print(employee.get_last_name())

class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def display_info(self):
        print(f"Name: {self.name}, Grade: {self.grade}")

s1 = Student("Reena", "A")
s1.display_info()   

s2 = Student("Lincy", "B") 
s2.display_info()   

class people:
    def __init__(self,name):
        self.name=name
        print(self.name)

    def _get_name(self):
        return self.name
    
    def _set_name(self,newname):
        self.name=newname
         

            
a = people("Lina") 
print(a.name)       

print(a._get_name())


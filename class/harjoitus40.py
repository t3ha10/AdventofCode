class Person:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
    def __repr__(self):
        return f"<{self.__class__.__name__} {self.first_name} {self.last_name}>"

class Student(Person):
    id_student = 0
    def __init__(self, first_name, last_name):
        super().__init__(first_name, last_name)
        Student.id_student += 1
        self.id = Student.id_student
        self.email = f"{self.first_name[0].lower()}{self.last_name[0].lower()}{self.id:06}@edu.taitotalo.fi"
    def __repr__(self):
        # return super().__str__()
        return f"<{self.__class__.__name__} {self.first_name} {self.last_name} ({self.id})>"
    
class Teacher(Person):
    def __init__(self, first_name, last_name, subject):
        super().__init__(first_name, last_name)
        self.subject = subject
        self.email = f"{self.first_name.lower()}.{self.last_name.lower()}@taitotalo.fi"











mika = Person('Mika', 'Suomalainen')
print(mika)
# <Person Mika Suomalainen>
seppo = Student('Seppo', 'Suomalainen')
print(f'{seppo} - Email: {seppo.email}')
# <Student Seppo Suomalainen (1)> - Email: ss000001@edu.taitotalo.fi
chrisu = Teacher('Christian', 'Finnberg', 'Python')
print(f'{chrisu} - Email: {chrisu.email}')
# <Teacher Christian Finnberg> - Email: christian.finnberg@taitotalo.fi
teijo = Student('Teijo', 'Tehokas')
print(f'{teijo} - Email: {teijo.email}')
# <Student Teijo Tehokas (2)> - Email: tt000002@edu.taitotalo.fi
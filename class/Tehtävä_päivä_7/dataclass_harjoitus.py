from dataclasses import dataclass, field

@dataclass
class Student:
    name: str
    course: str
    grade: float
    absences: int = field(default=0, repr=False)

    def is_passed(self):
        return self.grade >= 5

    @property
    def grade_student(self):
        return self.grade

    def can_take_exam(self):
        return self.absences <= 5

    def __str__(self):
        return f"{self.name} - {self.course} - {self.grade}"

anna = Student("Anna", "Python-ohjelmointi", 8.5)
pekka = Student("Pekka", "Python-ohjelmointi", 4.0)
laura = Student("Laura", "Python-ohjelmointi", 6.5)
jussi = Student("Jussi", "Python-ohjelmointi", 3.5)

students = [anna, pekka, laura, jussi]
# pass_students = []
# max_grade = None
# total_grade = 0
# exam_candidates = []


# for student in students:
#     if student.is_passed():
#         pass_students.append(student)
#     total_grade += student.grade_student
#     if max_grade == None or student.grade > max_grade.grade:
#         max_grade = student
#     if student.can_take_exam():
#         exam_candidates.append(student.name)
#     print(student)
# average_grade = total_grade / len(students)



print("Hyväksytyt opiskelijat:")
pass_students = [student for student in students if student.is_passed()]
for student in pass_students:
    print(student.name)

average_grade = sum(student.grade for student in students) / len(students)
print("Ryhmän keskiarvo:", average_grade)

print("Saadaan osallistua kokeeseen:")
exam_candidates = [student for student in students if student.can_take_exam()]
for student in exam_candidates:
    print(student.name)

max_grade = max(students, key=lambda student: student.grade)
print("Parhaimman arvosanan saaneen opiskelija:", max_grade)

    


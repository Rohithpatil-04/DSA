import threading
import time
from datetime import datetime


# create class student with constructor
class student:
    def __init__(self,roll_no,name,marks):
        self.roll_no = roll_no
        self.name = name
        self._marks = marks 
        self.admission_date = datetime.now()

# display
    def display(self):
        print("roll no:",self.roll_no)
        print("name:",self.name)
        print("marks:",self._marks)

#getter and setter

    def get_marks(self):
        return self._marks

    def set_marks(self,marks):
        if 0 <= marks <=100:
            self._marks = marks
        else:
            raise ValueError("invalid marks")



#buisness logic
    def calculate_grade(self):
        if self._marks >=80:
            return "A"

        elif self._marks >=70:
            return "B"

        elif self._marks >=60:
             return "C"

        elif self._marks >=50:
             return "D"

        else:
            return "F"



# department class to store multiple students

class department:
    def __init__(self,name):
        self.name = name

        self.students =[]


    def add_student(self,student):
     self.student.append(student)


    def display_students(self):
        for student in self.students:
            student.display()





#exception handling 
try:
    s1=student(1,"rohith",99)
    s2= student(2,"snehal",70)
    s3=student(3,"lavanya",90)


    s1.set_marks(98)


except ValueError as e:
    print("error:",e)


# date using datetime
print("admission date:",s1.admission_date.strftime("%d-%m-%y"))



#grade function

def grade(marks):
    if marks >=80:
        return "A"
    elif marks >=70:
        return "B"

    elif marks >=60:
        return "C"

    elif marks >=50:
        return "D"


    else:
        return "F"



    class department(student):
        def __init__(self,name):
            super().__init__(0,name,0)
            self.students =[]


        def add_student(self,student):
                self.student.append(student)
        
        
        def display_students(self):
              for student in self.students:
                    student.display()


        def calculate_grade(self):
            total = 0



        for student in self.students:
            total += student.get_marks()




        average = total / len(self.students)


    return grade(average)


#threading


def generate_report(dept):
    print("report generation started")
    time.sleep(2)

    print("department:",dept.name)
    print("grade:",dept.calculate_grade())


    dept.display_student()
    print("report completed")





dept = department("mca")


dept.add__student(s1)
dept.add__student(s2)
dept.add__student(s3)



print("\nstudent details:")
s1.display()
print("grade:",s1.calculate_grade())

print("\nall students:")
dept.display_students()


print("\n department grade:",dept.calculate_grade())



t1=threading.thread(target=generate_report,args=(dept,))


t1.start()

t1.join()





        
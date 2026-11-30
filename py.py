class student :
    def __init__(self,roll_no,name,marks):
        self.roll_no = roll_no
        self.name = name
        self._marks = marks


    def display(self):
        print("roll no:",self.roll_no)
        print("name:",self.name)
        print("marks:",self._marks)


    def get_marks(self):
        return self._marks

    def set_marks(self,marks):
        if 0<=marks <=100:
            self.__marks = marks
        else:
            raise ValueError("marks must be between 0 and 100")


s1=student(13,"rohit",99)
s1.display()

s1.set_marks(90)
print(s1.get_marks())
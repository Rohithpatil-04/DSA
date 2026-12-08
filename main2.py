import numpy as np
students=np.array(["sneha","minakshi","darshana","riya","harshita"])

marks=np.array([[15,43,44,75,72],[45,46,86,98,12],[50,89,57,63,72],[78,85,96,88,82],[59,65,74,72,8]])

#student wise average
sub_avg=marks.mean(axis=1)
print(sub_avg)

#number of failed student
failed=(marks<40).sum(axis=1)
print(failed)


#student need support
sup=students[sub_avg<50]
print(sup)

#higgest mark in all subject
high = marks.max(axis =0)
print(high)


#lowest mark
low = marks.min(axis=0)
print(low)



#find total marks obtained by each student
total_marks = marks.sum(axis=1)
print("total marks",total_marks)
for i in range (len(students)):
    print(students[i],total_marks[i])


#identify students scoring above 75% average
student_avg=marks.mean(axis=1)
print("studentaverage:",student_avg)
top_student = students[student_avg >75]
print(top_student)




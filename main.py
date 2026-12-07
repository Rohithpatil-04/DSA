import numpy as np
#create one dimensional array
marks=np.array([10,25,56,78,32])
print(marks)
#two dimensional array
marks=np.array([
    [15,43,44,75,72],[45,35,86,98,12],[56,89,57,63,72],[78,85,96,88,82]

])
print(marks)

#understand the properties of an array
print(marks.ndim)
print(marks.shape)
print(marks.size)
print(marks.dtype)



#array function
print(np.zeros((3,3)))
print(np.ones(((2,4))))

print(np.arange(1,11))
print(np.linspace(0,100,5))


#indexing and slicing
print(marks[0]) #marks of first student
print(marks[:,1]) #marks of second subject
print(marks[1,2]) #marks of second student thrid subject
print(marks[0:2,:]) #marks of first two students


#mathematical operation
print(marks+5)
print(marks * 2)
print(marks - 10)
print(marks/2)


#aggregation functions
print(marks.sum())
print(marks.mean())
print(marks.min())


#axis operation
print(marks.mean(axis=0)) #subject wise average
print(marks.mean(axis=1)) #subject-wise average
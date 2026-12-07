import numpy as np
# NumPy Topic: Import NumPy Library

students = np.array([
    [78, 82, 90, 65, 88],
    [90, 85, 70, 75, 80],
    [60, 55, 72, 68, 70]
])
# NumPy Topic: array() + 2D Array

print(students.shape)
# NumPy Topic: shape

print(students.size)
# NumPy Topic: size

print(students.ndim)
# NumPy Topic: ndim

print(students.dtype)
# NumPy Topic: dtype

zeros_array = np.zeros((3,5))
# NumPy Topic: zeros()

ones_array = np.ones((2,2))
# NumPy Topic: ones()

full_array = np.full((2,3),100)
# NumPy Topic: full()

identity = np.eye(4)
# NumPy Topic: eye()

numbers = np.arange(1,11)
# NumPy Topic: arange()

values = np.linspace(0,100,5)
# NumPy Topic: linspace()

random_marks = np.random.randint(40,101,(5,5))
# NumPy Topic: random.randint()

flat = students.flatten()
# NumPy Topic: flatten()

print(students[:,0])
# NumPy Topic: Indexing

print(students[1:3])
# NumPy Topic: Slicing

students = students + 5
# NumPy Topic: Arithmetic Operations

students[0][0] = 95
# NumPy Topic: Array Modification

print(students.itemsize)
# NumPy Topic: itemsize

print(students.nbytes)
# NumPy Topic: nbytes
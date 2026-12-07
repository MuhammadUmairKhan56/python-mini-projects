import numpy as np
sales = np.random.randint(100,1000,7)
print('7 days sales',sales)
print('Max sale',sales.max())
print('Min sale',sales.min())
print('Min',sales.mean())
print('Total',sales.sum())
print('Days >500',np.sum(sales>500))
project_number_2:
students_names = np.array(['Umair','Hasnain','Sahal','Saad','sinan'])
students_marks = np.array([80,40,90,80,10])
print(students_names)
print(students_marks)
print('Pass students',np.sum(students_marks>=50))
print('Fail students',np.sum(students_marks<50))
print('pass students average',np.mean(students_marks[students_marks>50]))
print('Topper',students_marks.max())
prject_3
arr = np.arange(1,25)
print(arr)
change_1 = arr.reshape(4,6)
print(change_1)
change_2 = change_1.reshape(3,8)
print(change_2)
print(change_2.max())
print(change_1.size ==change_2.size)









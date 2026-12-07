

import numpy as np



marks = np.random.randint(1, 10,(10,5))
print(marks)
# Subjects
subjects = np.array([
    "English",
    "Math",
    "Science",
    "Computer",
    "Urdu"
])

# NumPy Topic Used:
# array()


students = [

    "Ali",
    "Ahmed",
    "Usman",
    "Hamza",
    "Bilal",

    "Ahsan",
    "Saad",
    "Zain",
    "Abdullah",
    "Umair"

]
print(students)





def show_marks():

    print("\n")

    print("="*70)

    print("STUDENT MARKS SHEET")

    print("="*70)

    print("Subjects")

    print(subjects)

    print()

    print(marks)

    print()

    print("="*70)
show_marks()




# NumPy Topic Used:


def show_shape():

    print()

    print("Shape of Array")

    print(marks.shape)
show_shape()



# NumPy Topic Used:


def show_size():

    print()

    print("Total Elements")

    print(marks.size)
show_size()



# NumPy Topic Used:
# ndim


def show_dimension():

    print()

    print("Dimensions")

    print(marks.ndim)
show_dimension()



# NumPy Topic Used:
# dtype

def show_dtype():

    print()

    print("Data Type")

    print(marks.dtype)
show_dtype




while True:

    print("\n")

    print("="*60)

    print("Student Marks Analysis System")

    print("="*60)

    print("1. Show Marks Sheet")

    print("2. Show Shape")

    print("3. Show Size")

    print("4. Show Dimension")

    print("5. Show Data Type")

    print("6. Exit")

    print()

    choice = input("Enter Choice : ")



    if choice == "1":

        show_marks()



    elif choice == "2":

        show_shape()



    elif choice == "3":

        show_size()



    elif choice == "4":

        show_dimension()



    elif choice == "5":

        show_dtype()



    elif choice == "6":

        print()

        print("Thank You")

        break



    else:

        print()


# Function:
# Show One Student Marks

# NumPy Topic Used:
# Indexing

def show_student_marks():

    student_no = int(input("Enter Student Number (1-10): "))

    print("\n===================================")
    print("Student Name :", students[student_no - 1])
    print("Marks :", marks[student_no - 1])
    print("===================================")
show_student_marks()

# Function:
# Show One Subject Marks
#
# NumPy Topic Used:
# Slicing
# Indexing


def show_subject_marks():

    print("\nSubjects")
    print("1. English")
    print("2. Math")
    print("3. Science")
    print("4. Computer")
    print("5. Urdu")

    subject = int(input("\nEnter Subject Number (1-5): "))

    print("\n===================================")
    print("Subject :", subjects[subject - 1])
    print("Marks :")
    print(marks[:, subject - 1])
    print("===================================")
show_subject_marks()


# Function:
# Total Marks

# NumPy Topic Used:
# np.sum(axis=1)
# =====================================================

def total_marks():

    total = np.sum(marks, axis=1)

    print("\n========== TOTAL MARKS ==========\n")

    for i in range(len(students)):

        print(students[i], "=", total[i])
total_marks()



# Function:
# Average Marks
#
# NumPy Topic Used:
# np.mean(axis=1)

def average_marks():

    average = np.mean(marks, axis=1)

    print("\n========= AVERAGE MARKS =========\n")

    for i in range(len(students)):

        print(students[i], "=", round(average[i], 2))
average_marks()



# Function:
# Highest Marks
#
# NumPy Topic Used:
# np.max()


def highest_marks():

    highest = np.max(marks)

    print("\nHighest Marks :", highest)
highest_marks() 

# Function:
# Lowest Marks
#
# NumPy Topic Used:
# np.min()


def lowest_marks():

    lowest = np.min(marks)

    print("\nLowest Marks :", lowest)
lowest_marks()



# Function:
# Topper Student
#
# NumPy Topic Used:
# np.sum()
# np.argmax()


def topper_student():

    total = np.sum(marks, axis=1)

    topper = np.argmax(total)

    print("\n========== TOPPER ==========")
    print("Student :", students[topper])
    print("Total Marks :", total[topper])
    print("============================")
topper_student()



# Function:
# Lowest Student
#
# NumPy Topic Used:
# np.sum()
# np.argmin()


def lowest_student():

    total = np.sum(marks, axis=1)

    low = np.argmin(total)

    print("\n========== LOWEST STUDENT ==========")
    print("Student :", students[low])
    print("Total Marks :", total[low])
    print("====================================")
lowest_student()
# Function:
# Class Average
#
# NumPy Topic Used:
# np.mean()
def class_average():

    avg = np.mean(marks)

    print("\nClass Average =", round(avg,2))


# Function:
# Pass Students

# NumPy Topic Used:
# np.mean(axis=1)


def pass_students():

    average = np.mean(marks, axis=1)

    print("\n========== PASS STUDENTS ==========\n")

    for i in range(len(students)):

        if average[i] >= 50:

            print(students[i], "=", round(average[i],2))
pass_students()



# Function:
# Fail Students

# NumPy Topic Used:
# np.mean(axis=1)

def fail_students():

    average = np.mean(marks, axis=1)

    print("\n========== FAIL STUDENTS ==========\n")

    for i in range(len(students)):

        if average[i] < 50:

            print(students[i], "=", round(average[i],2))
# Function:
# Update Student Marks

# NumPy Topic Used:
# Array Modification
# Indexing


def update_marks():

    student = int(input("Enter Student Number (1-10): "))

    print("\nEnter New Marks")

    english = int(input("English : "))
    math = int(input("Math : "))
    science = int(input("Science : "))
    computer = int(input("Computer : "))
    urdu = int(input("Urdu : "))

    # NumPy Topic Used: Array Modification
    marks[student - 1] = [
        english,
        math,
        science,
        computer,
        urdu
    ]

    print("\nMarks Updated Successfully!")



# Function:
# Add Grace Marks
#
# NumPy Topic Used:
# Arithmetic Operations


def add_grace_marks():

    global marks

    grace = int(input("Enter Grace Marks : "))

    # NumPy Topic Used: Arithmetic Operations
    marks = marks + grace

    print("\nGrace Marks Added Successfully!")



# Function:
# Flatten Array
#
# NumPy Topic Used:
# flatten()



# Function:
# Item Size
#
# NumPy Topic Used:
# itemsize

def show_itemsize():

    print("\n========== ITEM SIZE ==========")

    # NumPy Topic Used: itemsize
    print("Item Size :", marks.itemsize, "Bytes")


# Function:
# Total Memory Used
#
# NumPy Topic Used:
# nbytes


def show_nbytes():

    print("\n========== TOTAL MEMORY ==========")

    # NumPy Topic Used: nbytes
    print("Memory :", marks.nbytes, "Bytes")



# Function:
# Search Student
#
# NumPy Topic Used:
# Indexing


def search_student():

    name = input("Enter Student Name : ").capitalize()

    if name in students:

        index = students.index(name)

        print("\n========== STUDENT FOUND ==========")

        print("Name :", students[index])

        # NumPy Topic Used: Indexing
        print("Marks :", marks[index])

    else:

        print("\nStudent Not Found")



# Function:
# Subject Topper
#
# NumPy Topic Used:
# Indexing
# argmax()


def subject_topper():

    print("\n1. English")
    print("2. Math")
    print("3. Science")
    print("4. Computer")
    print("5. Urdu")

    subject = int(input("\nEnter Subject Number : "))

    # NumPy Topic Used: Indexing
    subject_marks = marks[:, subject - 1]

    # NumPy Topic Used: argmax()
    topper = np.argmax(subject_marks)

    print("\n========== SUBJECT TOPPER ==========")

    print("Subject :", subjects[subject - 1])

    print("Student :", students[topper])

    print("Marks :", subject_marks[topper])



# Function:
# Subject Lowest
#
# NumPy Topic Used:
# Indexing
# argmin()

def subject_lowest():

    print("\n1. English")
    print("2. Math")
    print("3. Science")
    print("4. Computer")
    print("5. Urdu")

    subject = int(input("\nEnter Subject Number : "))

    # NumPy Topic Used: Indexing
    subject_marks = marks[:, subject - 1]

    # NumPy Topic Used: argmin()
    lowest = np.argmin(subject_marks)

    print("\n========== SUBJECT LOWEST ==========")

    print("Subject :", subjects[subject - 1])

    print("Student :", students[lowest])

    print("Marks :", subject_marks[lowest])
subject_lowest()
# Menu Options
print("14. Update Student Marks")
print("15. Add Grace Marks")
print("16. Flatten Array")
print("17. Show Item Size")
print("18. Show Total Memory")
print("19. Search Student")
print("20. Subject Topper")
print("21. Subject Lowest")

# Menu Conditions 

if choice ==():
    print("no its wrong number")


elif choice == "14":

    update_marks()

elif choice == "15":

    add_grace_marks()

elif choice == "16":

    flatten_array()

elif choice == "17":

    show_itemsize()

elif choice == "18":

    show_nbytes()

elif choice == "19":

    search_student()

elif choice == "20":

    subject_topper()

elif choice == "21":

    subject_lowest()


# Function:
# Show Result Card
#
# NumPy Topics Used:
# sum(axis=1)
# mean(axis=1)
# Indexing


def result_card():

    student = int(input("Enter Student Number (1-10): "))

    index = student - 1

    # NumPy Topic Used: Indexing
    student_marks = marks[index]

    # NumPy Topic Used: sum(axis=1)
    total = np.sum(student_marks)

    # NumPy Topic Used: mean()
    average = np.mean(student_marks)

    percentage = (total / 500) * 100


    # Grade System

    if percentage >= 90:
        grade = "A+"

    elif percentage >= 80:
        grade = "A"

    elif percentage >= 70:
        grade = "B"

    elif percentage >= 60:
        grade = "C"

    elif percentage >= 50:
        grade = "D"

    else:
        grade = "F"


    print("\n")

    print("="*55)
    print("          STUDENT RESULT CARD")
    print("="*55)

    print("Student Name :", students[index])

    print()

    print(subjects[0], ":", student_marks[0])
    print(subjects[1], ":", student_marks[1])
    print(subjects[2], ":", student_marks[2])
    print(subjects[3], ":", student_marks[3])
    print(subjects[4], ":", student_marks[4])

    print()

    print("-"*55)

    print("Total Marks      :", total)

    print("Average Marks    :", round(average,2))

    print("Percentage       :", round(percentage,2), "%")

    print("Grade            :", grade)

    if grade == "F":

        print("Status           : FAIL")

    else:

        print("Status           : PASS")

    print("="*55)




# Function:
# Show Percentage of Every Student
#
# NumPy Topics Used:
# sum(axis=1)


def show_percentages():

    print("\n")

    print("="*55)

    print("PERCENTAGE REPORT")

    print("="*55)

    # NumPy Topic Used: sum(axis=1)

    totals = np.sum(marks, axis=1)

    for i in range(len(students)):

        percentage = (totals[i] / 500) * 100

        print(students[i], "=", round(percentage,2), "%")




# Function:
# Grade Report
#
# NumPy Topics Used:
# sum(axis=1)


def grade_report():

    print("\n")

    print("="*55)

    print("GRADE REPORT")

    print("="*55)

    totals = np.sum(marks, axis=1)

    for i in range(len(students)):

        percentage = (totals[i]/500)*100

        if percentage >= 90:
            grade = "A+"

        elif percentage >= 80:
            grade = "A"

        elif percentage >= 70:
            grade = "B"

        elif percentage >= 60:
            grade = "C"

        elif percentage >= 50:
            grade = "D"

        else:
            grade = "F"

        print(students[i], "=", grade)




# Add These Menu Options


print("22. Student Result Card")
print("23. Percentage Report")
print("24. Grade Report")




# Add These Menu Conditions

if choice == ():
    print('its wrong number')
elif choice == "22":

    result_card()

elif choice == "23":

    show_percentages()

elif choice == "24":

    grade_report()


# Function:
# Subject Wise Average
#
# NumPy Topics Used:
# mean(axis=0)
# Indexing


def subject_average():

    print("\n======================================")
    print("      SUBJECT WISE AVERAGE")
    print("======================================")

    # NumPy Topic Used: mean(axis=0)
    averages = np.mean(marks, axis=0)

    for i in range(len(subjects)):

        print(subjects[i], "=", round(averages[i],2))





# Function:
# Highest Marks in Every Subject
#
# NumPy Topics Used:
# max(axis=0)


def highest_subject_marks():

    print("\n======================================")
    print(" HIGHEST MARKS OF EACH SUBJECT")
    print("======================================")

    # NumPy Topic Used: max(axis=0)
    highest = np.max(marks, axis=0)

    for i in range(len(subjects)):

        print(subjects[i], "=", highest[i])





# Function:
# Lowest Marks in Every Subject
#
# NumPy Topics Used:
# min(axis=0)


def lowest_subject_marks():

    print("\n======================================")
    print(" LOWEST MARKS OF EACH SUBJECT")
    print("======================================")

    # NumPy Topic Used: min(axis=0)
    lowest = np.min(marks, axis=0)

    for i in range(len(subjects)):

        print(subjects[i], "=", lowest[i])




# Function:
# Complete Class Report
#
# NumPy Topics Used:
# sum(axis=1)
# mean(axis=1)


def class_report():

    print("\n==============================================================")
    print("                     CLASS REPORT")
    print("==============================================================")

    # NumPy Topic Used: sum(axis=1)
    totals = np.sum(marks, axis=1)

    # NumPy Topic Used: mean(axis=1)
    averages = np.mean(marks, axis=1)

    for i in range(len(students)):

        percentage = (totals[i] / 500) * 100

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        else:
            grade = "F"

        print("-------------------------------------------")
        print("Student    :", students[i])
        print("Total      :", totals[i])
        print("Average    :", round(averages[i],2))
        print("Percentage :", round(percentage,2),"%")
        print("Grade      :", grade)






# Function:
# Project Statistics
#
# NumPy Topics Used:
# max()
# min()
# mean()


def project_statistics():

    print("\n======================================")
    print("        PROJECT STATISTICS")
    print("======================================")

    # NumPy Topic Used: max()
    print("Highest Marks :", np.max(marks))

    # NumPy Topic Used: min()
    print("Lowest Marks  :", np.min(marks))

    # NumPy Topic Used: mean()
    print("Class Average :", round(np.mean(marks),2))

    print("Students      :", len(students))

    print("Subjects      :", len(subjects))





# Function:
# NumPy Topics Used in Project

def numpy_topics():

    print("\n======================================")
    print("     NUMPY TOPICS USED")
    print("======================================")

    print("✔ array()")
    print("✔ random.randint()")
    print("✔ shape")
    print("✔ size")
    print("✔ ndim")
    print("✔ dtype")
    print("✔ Indexing")
    print("✔ Slicing")
    print("✔ sum()")
    print("✔ mean()")
    print("✔ max()")
    print("✔ min()")
    print("✔ argmax()")
    print("✔ argmin()")
    print("✔ flatten()")
    print("✔ Arithmetic Operations")
    print("✔ Array Modification")
    print("✔ itemsize")
    print("✔ nbytes")

# Menu Options
print("25. Subject Average")
print("26. Highest Subject Marks")
print("27. Lowest Subject Marks")
print("28. Class Report")
print("29. Project Statistics")
print("30. NumPy Topics Used")

# Menu Conditions

if choice == ():
    print('no its empty or wo')
elif choice == "25":

    subject_average()

elif choice == "26":

    highest_subject_marks()

elif choice == "27":

    lowest_subject_marks()

elif choice == "28":

    class_report()

elif choice == "29":

    project_statistics()

elif choice == "30":

    numpy_topics()
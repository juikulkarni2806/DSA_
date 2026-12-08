#student Performance Analysis
import numpy as np 
students=np.array(["Sneha","Minakshi","Darshana","Dev","Harshit"])
print(students)
marks=np.array([[18,28,33,45,23],[12,13,22,45,55],[33,44,34,55,65],[22,43,55,76,88],[54,53,77,65,48]])
stud_avg=marks.mean(axis=1)
print(stud_avg)
sub_avg=marks.mean(axis=0)
print(sub_avg)
#Failed Students
failed=(marks<40).sum(axis=1)
print(failed)
#Student needs support
sup=students
high=marks.max(axis=0)
print(high)
low=marks.min(axis=0)
print(low)
#Total marks by each Student
Total_marks=marks.sum(axis=1)
print("Total Marks:",Total_marks)
for i in range(len(students)):
    print(students[i],Total_marks[i])
student_avg=marks.mean(axis=1)
print("Students averages: ",student_avg)
top_student=students[student_avg>55]
print("Student Scoring Above 55:",top_student)



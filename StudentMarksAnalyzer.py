subjects = []
marks = []

number_oF_subjects = int(input("Enter number of subjects: "))

for i in range(1,number_oF_subjects+1):
    subject = input(f'Enter {i} subjects name: ')
    subjects.append(subject)
    mark = int(input(f"Enter {subject} marks: "))
    marks.append(mark)

total_marks = sum(marks)
avg_marks = total_marks/len(subjects)

highest_number = max(marks)
lowest_marks = min(marks)

print("\nStudent Marks")
for i in range(len(subjects)):
    print(f"{subjects[i]} : {marks[i]}")

print(f"Total Marks: {total_marks}")
print(f"Average Marks: {avg_marks}")
print(f"Highest Marks: {highest_number}")
print(f"Lowest Marks: {lowest_marks}")



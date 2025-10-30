def calculate(avg):
    if 80<=avg<=100:
        return 'A'
    elif 60<=avg<=79:
        return 'B'
    elif 40<=avg<59:
        return 'C'
    else:
        return 'F'

def new_student():
    name = input("Enter your name: ")
    roll_number = int(input("Enter your roll number: "))

    marks = []
    for mark in range(1,4):
        number = int(input(f"Enter marks for subject {mark}: "))
        marks.append(number)
    
    total = sum(marks)
    avg = total/3
    grade = calculate(avg)

    record = f"Name: {name},\nRoll Number: {roll_number}\nTotal Marks:{total}\nAverage Marks: {avg}\nGrade: {grade}\n \n "

    with open(f"{name}.txt",'w') as f:
        f.write(record)
    
    print("\n Student record added successfully")

new_student()

def search():
    with open('Ashim.txt','r') as f:
        data = f.readlines()
        print(data)

search()
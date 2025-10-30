import time,os
def new_user():
    name = input("Enter your name: ")
    roll_number = int(input('Enter your roll number: '))
    age = int(input("Enter your age: "))
    email = input("Enter your email: ")
    subject_number = int(input("Enter number of subjects: "))

    marks = []

    for i in range(1,subject_number+1):
        mark = int(input(f"Enter your marks {i}: "))
        marks.append(mark)

    record = f"Name: {name}\nRoll Number: {roll_number}\nAge: {age}\nMarks: {marks}\nEmail: {email}"
    
    with open(f"{name}.txt",'w') as f:
        f.write(record)
    print(f"New Student name {name} details added successfully")
        
def view_all_students():
    files = [f for f in os.listdir() if f.endswith(".txt")]

    if not files:
        print("No student files found.")
        return

    print("\n============= All Student Records =============\n")

    for filename in files:
        print(f"File: {filename}")
        print("------------------------------------")
        with open(filename, "r") as f:
            data = f.read()
            print(data)
        print("------------------------------------\n")
def search_student():
    roll_number = int(input("Enter a roll number: "))
    files = [f for f in os.listdir() if f.endswith(".txt")]

    if not files:
        print("No student files found.")
        return
    
    for filename in files:
        with open(filename,'r') as f:
            data = f.readlines()
            for i in data:
                if f"Roll Number: {roll_number}" in i:
                    print("Student Found: ",data)
                    break

def search_student_by_name():
    name = input("Enter a name for search: ")
    try:
        with open(f"{name}.txt",'r') as f:
            data = f.readlines()
            print()
            print(f"____________{name.capitalize()} ko Details hai sathi haru____________")
            for i in data:
                print(i.strip())
            print()
            print()
    except FileNotFoundError:
        print()
        print(" _____________________________________________________")
        print("|File xaina ta kanxa folder ma ta. Kasto ho k timi ta.|")
        print(" _____________________________________________________")
        print()

def delete():
    name = input("Enter a name of student to delete records: ")
    try:
        os.remove(f'{name}.txt')
        print(f"{name}.txt deleted successfully. ")
    except:
        print()
        print("File Not Found Error hai")
        print()
        

def main():
    while True:
        print("===== Student Management System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Search student file by their name: ")
        print("6. Exit")

        choice = int(input("Enter your choice: "))

        if choice ==1:
            new_user()
        elif choice==2:
            view_all_students()
        elif choice == 3:
            search_student()
        elif choice == 4:
            delete()
        elif choice == 5:
            search_student_by_name()
        elif choice == 6:
            print("_________________________")
            print("Loading..........")
            print("_________________________")
            time.sleep(2)
            print()
            print("Thank You!")
            print()
            break
        else:
            print("Invalid Input. Please enter correct value.")

if __name__ == "__main__":
    main()

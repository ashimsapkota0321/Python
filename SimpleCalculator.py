def add(num1,num2):
    print("The sum of two number is:",num1+num2)

def subtract(num1,num2):
    print("The difference of two number is:",num1-num2)

def multi(num1,num2):
    print("The product of two number is: ",num1*num2)

def div(num1,num2):
    print("The division of two number is ",num1/num2)

def main():
    while True:
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")
        try:
            choice = int(input("Enter your choice: "))
            if 0< choice <=4:
                num1 = int(input("Enter first number: "))
                num2 = int(input("Enter second number: "))

                if choice == 1:
                    add(num1=num1,num2=num2)
                elif choice == 2:
                    subtract(num1=num1,num2=num2)
                elif choice == 3:
                    multi(num1=num1,num2=num2)
                elif choice == 4:
                    div(num1=num1,num2=num2)
            elif choice == 5:
                print(" +++++++++")
                print("|C A S I O|")
                print(" +++++++++")
                break
            else:
                print(" ----------------------------------------")
                print("|Invalid Input. Please enter from 1 to 5.|")
                print(" ----------------------------------------")
        except:
            print(" ------------------------------------------")
            print("|Invalid Input. Please enter numeric value.|")
            print(" ------------------------------------------")

if __name__ == "__main__":
    main()
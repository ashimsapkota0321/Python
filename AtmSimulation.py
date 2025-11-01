balance = 1000

def check_balance():
    global balance
    print(f"You have {balance} in your bank.")

def deposit_money():
    global balance
    deposit = int(input("Enter money to deposit: "))
    if deposit < 50:
        print("Deposit money most be more than 50.")
    else:
        balance += deposit
        print(f"{deposit} money has been added in your account")

def withdraw_money():
    global balance
    withdraw = int(input("Enter money to withdraw: "))
    if withdraw > balance:
        print("Insufficient Balance. Please check your balance.")
    elif withdraw < 50:
        print("Withdraw money most be more than 50.")
    else:
        balance -= withdraw
        print(f"{withdraw} money has been withdraw from your account.")

def main():
    while True:
        print()
        print("ATM Simulation")
        print()
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            check_balance()
        elif choice == 2:
            deposit_money()
        elif choice == 3:
            withdraw_money()
        elif choice == 4:
            print()
            print("Thank you. Visit Again. Namaskar")
            break

if __name__ == "__main__":
    main()


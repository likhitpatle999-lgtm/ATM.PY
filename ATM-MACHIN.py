import csv
import os

FILE_NAME = "ATM_Accounts.csv"

HEADERS = [
    "Account Number",
    "Account Holder Name",
    "Address",
    "Contact Number",
    "Balance"
]


# 1. CREATE ACCOUNT
def create_account():

    account_number = int(input("Enter Account Number: "))
    name = input("Enter Account Holder Name: ")
    address = input("Enter Address: ")
    contact = input("Enter Contact Number: ")
    balance = float(input("Enter Current Balance: "))

    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(HEADERS)

        writer.writerow([
            account_number,
            name,
            address,
            contact,
            balance
        ])

    print("Your account is created successfully!")
    print("Your Account Number is:", account_number)


# 2. DEPOSIT MONEY
def deposit_money():

    account_number = int(input("Enter Account Number: "))
    amount = float(input("Enter deposited money: "))

    rows = []

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    found = False

    for row in rows[1:]:

        if int(row[0]) == account_number:

            current_balance = float(row[4])
            new_balance = current_balance + amount

            row[4] = new_balance

            found = True

            print("Your money has been deposited successfully!")
            print("Current Balance:", new_balance)

            break

    if found:

        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

    else:
        print("Account not found.")


# 3. WITHDRAW MONEY
def withdraw_money():

    account_number = int(input("Enter Account Number: "))
    amount = float(input("Enter amount to withdraw: "))

    rows = []

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    found = False

    for row in rows[1:]:

        if int(row[0]) == account_number:

            current_balance = float(row[4])

            if amount > current_balance:

                print("Your account does not have enough money.")

            else:

                new_balance = current_balance - amount
                row[4] = new_balance

                print("Amount successfully withdrawn.")
                print("Current Balance:", new_balance)

            found = True
            break

    if found:

        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

    else:
        print("Account not found.")


# 4. SHOW BALANCE
def show_balance():

    account_number = int(input("Enter Account Number: "))

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)
        rows = list(reader)

    found = False

    for row in rows[1:]:

        if int(row[0]) == account_number:

            print("Account Holder:", row[1])
            print("Address:", row[2])
            print("Contact Number:", row[3])
            print("Current Balance:", row[4])

            found = True
            break

    if not found:
        print("Account not found.")


# ATM MENU
def menu():

    print("\n========================")
    print("       ATM SYSTEM")
    print("========================")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Show Balance")
    print("5. Exit")
    print("========================")


# MAIN PROGRAM
while True:

    menu()

    ch = int(input("Enter your choice: "))

    if ch == 1:

        create_account()

    elif ch == 2:

        if os.path.exists(FILE_NAME):
            d…
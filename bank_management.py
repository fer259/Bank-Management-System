accounts = {}

while True:
    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Account Holder Name: ")
        accounts[name] = 0
        print("Account Created Successfully!")

    elif choice == "2":
        name = input("Enter Account Holder Name: ")
        if name in accounts:
            amount = float(input("Enter Amount to Deposit: "))
            accounts[name] += amount
            print("Money Deposited Successfully!")
        else:
            print("Account Not Found!")

    elif choice == "3":
        name = input("Enter Account Holder Name: ")
        if name in accounts:
            amount = float(input("Enter Amount to Withdraw: "))
            if amount <= accounts[name]:
                accounts[name] -= amount
                print("Money Withdrawn Successfully!")
            else:
                print("Insufficient Balance!")
        else:
            print("Account Not Found!")

    elif choice == "4":
        name = input("Enter Account Holder Name: ")
        if name in accounts:
            print("Current Balance:", accounts[name])
        else:
            print("Account Not Found!")

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

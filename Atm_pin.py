#ATM Pin
correct_pin = "1234"  
balance = 5000         

pin = input("Enter your PIN: ")

if pin == correct_pin:
    print("\nLogin Successful!")
    print("1. Withdraw Money")
    print("2. Deposit Money")

    choice = int(input("Select an option (1 or 2): "))

    if choice == 1:
        amount = float(input("Enter amount to withdraw: "))
        if amount <= balance:
            balance -= amount
            print(f"Withdrawal Successful! Remaining Balance: ₹{balance}")
        else:
            print("Insufficient Balance!")

    elif choice == 2:
        amount = float(input("Enter amount to deposit: "))
        balance += amount
        print(f"Deposit Successful! Updated Balance: ₹{balance}")

    else:
        print("Invalid Option!")

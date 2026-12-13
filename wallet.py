balance = 0
transactions = []

def deposit(amount):
    global balance
    if amount <= 0:
        print("Error: Amount deposited must be greater than 0 Ugx.")
        return
    balance += amount
    transactions.append({"type": "deposit", "amount": amount, "balance": balance})
    print(f'Deposited UGX {amount: }. New balance: UGX {balance: }.')


def withdraw(amount):
    global balance
    if amount <= 0:
        print("Error: Amount withdrawn must be greater than 0 Ugx.")
        return
    if amount > balance:
        print(f"Declined: Insufficient funds. Available balance: UGX {balance: }.")
        return
    balance -= amount
    transactions.append({"type": "withdraw", "amount": amount, "balance": balance})
    print(f'Withdrew UGX {amount: }. New balance: UGX {balance: }.')


def show_history():
    if not transactions:
        print("No transactions found.")
        return
    print("\n  Transaction History  ")
    for tx in transactions:
        print(f"{tx['type']:<10} | UGX {tx['amount']:>10} | Balance: UGX {tx['balance']:>10}")


while True:
    print("\n UGX MOBILE WALLET ")
    print("1. Deposit 2. Withdraw  3.Balance  4. Transaction History  5. Exit")
    choice = input("Enter your choice (1-5): ").strip()

    if choice == '1':
        try:
            amount = float(input("Enter amount to deposit: "))
            deposit(amount)
        except ValueError:
            print("Error: Please enter a valid number.")
    elif choice == '2':
        try:
            amount = float(input("Enter amount to withdraw: "))
            withdraw(amount)
        except ValueError:
            print("Error: Please enter a valid number.")
    elif choice == '3':
        print(f"Current balance: UGX {balance: }")
    elif choice == '4':
        show_history()
    elif choice == '5':
        print("Thank you for using UGX Mobile Wallet!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")
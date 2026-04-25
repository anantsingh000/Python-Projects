
# Simulated database of accounts
accounts = {
    "Premium_Client_01": {
        "balance": 1000.0,
        "history": []
    }
}

def check_balance(user):
    balance = accounts[user]["balance"]
    print(f"\n[SYSTEM]: Verified Balance for {user}")
    print(f"Available Funds: ₹{balance:,.2f}")

def deposit(user):
    amount = float(input("Enter credit amount: ₹"))
    if amount <= 0:
        print("[!] Transaction Failed: Invalid amount.")
        return

    accounts[user]["balance"] += amount
    accounts[user]["history"].append(f"CREDIT: +₹{amount:,.2f}")
    print(f"Successfully credited ₹{amount:,.2f} to your account.")

def withdraw(user, daily_limit=5000):
    balance = accounts[user]["balance"]
    amount = float(input(f"Enter withdrawal amount (Limit ₹{daily_limit}): ₹"))

    if amount > daily_limit:
        print(f"[!] Alert: This exceeds your daily limit of ₹{daily_limit}.")
    elif amount > balance:
        print("[!] Alert: Insufficient funds for this request.")
    elif amount <= 0:
        print("[!] Error: Invalid withdrawal amount.")
    else:
        accounts[user]["balance"] -= amount
        accounts[user]["history"].append(f"DEBIT: -₹{amount:,.2f}")
        print(f"Transaction Complete. Please collect your ₹{amount:,.2f}.")

def show_statement(user):
    print(f"\n--- AUDIT LOG FOR: {user} ---")
    history = accounts[user]["history"]

    if not history:
        print("No recent activity recorded.")
    else:
        for entry in history:
            print(f" \u00bb {entry}")
    print("-" * 30)
# Assuming atm_service now accepts a 'session_id' or 'user' parameter

# Simulated active user session
current_user = "Premium_Client_01"

while True:
    print("\n" + "="*25)
    print("  ELITE BANKING PORTAL  ")
    print("="*25)
    print(" [A] Account Overview")
    print(" [B] Fund Credit (Deposit)")
    print(" [C] Secure Withdrawal")
    print(" [D] Transaction History")
    print(" [X] Terminate Session")
    print("-" * 25)

    # Using .upper() to make the menu case-insensitive (A or a)
    choice = input("Selection: ").upper()

    if choice == "A":
        # Passing a parameter to the service
        check_balance(user=current_user)

    elif choice == "B":
        deposit(user=current_user)

    elif choice == "C":
        # Example of adding a limit parameter logic
        withdraw(user=current_user, daily_limit=5000)

    elif choice == "D":
        show_statement(user=current_user)

    elif choice == "X":
        print("\nThank you for choosing Elite Banking. Safe travels!")
        break

    else:
        print("\n[!] Error: Command not recognized. Please try again.")
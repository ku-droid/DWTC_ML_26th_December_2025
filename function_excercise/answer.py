accounts = {}

admin_user = "admin"
admin_pass = "admin123"


def create_account():
    name = input("Enter your username: ")
    if name in accounts:
        print("Username already exists!")
        return
    password = input("Enter your password: ")
    balance = float(input("Enter initial deposit: "))
    accounts[name] = {"password": password, "balance": balance}
    print(f"Account created for {name} with balance ${balance}")


def deposit(user):
    amount = float(input("Enter amount to deposit: "))
    accounts[user]["balance"] += amount
    print(f"${amount} deposited. New balance: ${accounts[user]['balance']}")


def withdraw(user):
    amount = float(input("Enter amount to withdraw: "))
    if amount <= accounts[user]["balance"]:
        accounts[user]["balance"] -= amount
        print(f"${amount} withdrawn. New balance: ${accounts[user]['balance']}")
    else:
        print("Insufficient funds!")


def check_balance(user):
    print(f"Balance for {user}: ${accounts[user]['balance']}")


def admin_view():
    print("\n--- All Accounts ---")
    if not accounts:
        print("No user accounts.")
        return
    for user, info in accounts.items():
        print(f"User: {user}, Balance: ${info['balance']}")


def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == admin_user and password == admin_pass:
        print("Welcome Admin!")
        while True:
            print("\nAdmin Menu:")
            print("1. View All Accounts")
            print("2. Logout")
            choice = input("Enter choice: ")
            if choice == "1":
                admin_view()
            elif choice == "2":
                print("Logging out...")
                break
            else:
                print("Invalid choice!")
        return None
    elif username in accounts and accounts[username]["password"] == password:
        print(f"Welcome {username}!")
        return username
    else:
        print("Invalid credentials!")
        return None


while True:
    print("\n--- Mini Bank ---")
    print("1. Login")
    print("2. Create Account")
    print("3. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        user = login()
        # User menu
        while user:
            print("\nUser Menu:")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Logout")
            action = input("Enter your choice: ")

            if action == "1":
                deposit(user)
            elif action == "2":
                withdraw(user)
            elif action == "3":
                check_balance(user)
            elif action == "4":
                print("Logging out...")
                user = None
            else:
                print("Invalid choice!")

    elif choice == "2":
        create_account()
    elif choice == "3":
        print("Thank you for banking with us!")
        break
    else:
        print("Invalid choice!")

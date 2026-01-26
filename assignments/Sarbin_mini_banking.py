# Mini banking app


accounts = {
    "alice": {"password": "alice123", "balance": 500},
    "jack": {"password": "jack123", "balance": 600},
    "ramu": {"password": "ramu123", "balance": 1000},
}


def login(username, password):
    if username == "admin":
        if password == "admin123":
            return "admin"
    else:
        for username_check, details in accounts.items():
            if username == username_check:
                if password == details["password"]:
                    print(
                        f"\nWelcome {username_check} to your personal banking assistant\n"
                    )
                    return "user"


def register():
    print("\nStarting registration:")
    new_accountname = input("Enter Name:\t")
    new_password = input("Enter Your Password\t")
    new_confirmation_password = input("Enter Password again for confirmation\t")
    if new_password == new_confirmation_password:  # password verification
        new_balance = input("enter balance\t")
        new_balance = int(new_balance)
        accounts.update(
            {new_accountname: {"password": new_password, "balance": new_balance}}
        )
        print("------------registrarion sucessful-------------")
        print("\n----------Thank you for visiting-------------")
    else:
        print("password didn't matched try again")
        register()


def balance_check(name_check):
    print("Entered balance check")
    for name, details in accounts.items():
        if name_check == name:
            # print (f"{name_check} your current balance is ${details["balance"]}\n")
            # print(f"{name_check} your current balance is  {details["balance"]}\n")
            print("\n---------Thank you for visiting---------")


def deposit(name_check):
    print("Making deposit")
    deposit_amount = input("Enter amount to deposit \t")
    deposit_amount = int(deposit_amount)
    for name, details in accounts.items():
        if name_check == name:
            details["balance"] += deposit_amount
            # print (f"{name_check} your new balance after deposit of ${deposit_amount} is ${details["balance"]}\n")
            print("\n---------Thank you for visiting---------")


def withdraw(name_check):
    print("Making Withdrawal")
    withdraw_amount = input("Enter amount to withdraw \t")
    withdraw_amount = int(withdraw_amount)
    for name, details in accounts.items():
        if name_check == name:
            if withdraw_amount <= details["balance"]:
                details["balance"] -= withdraw_amount
                # print (f"{name_check} your new balance after withdrawal of ${withdraw_amount} is ${details["balance"]}")
                print("---------Thank you for visiting---------")
            else:
                # print (f"Insufficent Balance. Your current balance is {details["balance"]}")
                print("---------Thank you for visiting---------")
                withdraw(name_check)


# main Program

while True:
    """This program takes name and pass key as a input in string format.
    To check login credentials it acess the login function.
    As per the login details depending upon admin or user other functions are acessed to perform the operation

    """
    check = input("Enter 1 to login 2 to exit\t")
    check = int(check)
    if check == 1:
        name = input("enter username\t")
        passkey = input("enter pasword\t")
        login_message = login(name, passkey)

        if login_message == "admin":
            while True:
                option1 = input(
                    "\nEnter \n1 For registration\n2 To see the record\t 3 for logout"
                )
                option1 = int(option1)
                if option1 == 1:
                    register()
                elif option1 == 2:
                    print(accounts)
                elif option1 == 3:
                    break
                else:
                    print("wrong option")
        elif login_message == "user":
            while True:
                option2 = input(
                    "\nEnter your option: \n1 to check balance, \n2 to deposit, \n3 to withdraw \n4 to logout\t"
                )
                option2 = int(option2)
                if option2 == 1:
                    balance_check(name)
                elif option2 == 2:
                    deposit(name)
                elif option2 == 3:
                    withdraw(name)
                elif option2 == 4:
                    print("--------Exiting-----------")
                    break
                else:
                    print("wrong option selected.")
        else:
            print("User doesnot exist.")

    elif check == 2:
        break
    else:
        print("Wrong option selected. Enter 1 to login 2 to exit\t")

phone_book = {
    "admin": "9841424344",
    "jack": "9841235689",
    "raju": "9845689756",
    "ram": "9888888888",
    "alice": "9841131444",
}


def print_pattern():
    print("your phone book".center(100, "_"))
    print("Name".center(49, " "), end="")
    print("||", end="")
    print("Number".center(49, " "))
    print("".center(100, "_"))


def view():
    print_pattern()
    sorted_phone_book = dict(sorted(phone_book.items()))
    for name, number in sorted_phone_book.items():
        print(name.center(49, " "), end="")
        print("||", end="")
        print(number.center(49, " "))


def search():
    name_to_search = input("Enter name to search \t")
    sorted_phone_book = dict(sorted(phone_book.items()))
    print_pattern()
    found = False
    for name_check, number_check in sorted_phone_book.items():
        if name_to_search in name_check:
            print(name_check.center(49, " "), end="")
            print("||", end="")
            print(number_check.center(49, " "))
            found = True
    if not found:
        print("No matched contact found. Please enter correct details.")
        search()


def add_record(**name):
    print(name)
    for key in name:
        print(key)
        if key in phone_book:
            print(f"Contact '{key}' already exists. Record not added.")
            return

    phone_book.update(name)
    print("------------------ contact updated -----------------")
    sorted1 = dict(sorted(phone_book.items()))
    print(sorted1)


def delete_record():
    name_to_delete = input("Enter name delete \t")
    for name_check, number_check in phone_book.items():
        if name_to_delete == name_check:
            del phone_book[name_to_delete]
            print("Contact Deleted")
            break

    if name_to_delete != name_check:
        print("Contact not found. Please enter valid name\n")
        delete_record()


while True:
    check = input(
        "Enter \nv to view all contacts\ns to search contact\na to add contact\nd to delete contact\ne to exit\t"
    )
    if check.lower() == "v":
        view()
    elif check.lower() == "s":
        search()
    elif check.lower() == "a":
        add_name = input("Enter name to add \t")
        add_number = input("Enter the phone number\t")
        add_record(**{add_name: add_number})
    elif check.lower() == "d":
        delete_record()
    elif check.lower() == "e":
        break

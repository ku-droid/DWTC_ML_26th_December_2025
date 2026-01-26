# **Exercise 3: Inventory Management**
# ```python
# """
# Create an inventory system with:
# 1. Add products (id, name, price, quantity)
# 2. Update quantity
# 3. Calculate total inventory value
# 4. Find products below minimum stock (< 5)
# 5. Generate sales report when items are sold
# """
# # Your code here
# ```
products = [{"id": 0, "details": {"name": "vram", "price": 2000.00, "quantity": 3}}]

while True:
    a = int(
        input(
            "what do you want to do\n 1 for add product\n 2 for display \n 3 for update quantity"
        )
    )
    if a == 0:
        break
    if a == 1:
        id = int(input("enter the id of the product"))
        name = input("enter the name of the product")
        price = float(input("enter the price of the product"))
        quantity = input("enter the quantity of the product")
        product = {
            "id": id,
            "details": {"name": name, "price": price, "quantity": quantity},
        }

        products.append(product)

    if a == 2:
        print(products)

    if a == 3:
        print("you are updating quantity")

        id = int(input("enter the product id to update"))
        quantity = int(input("Enter the updated quantity"))

        for items in products:
            if items["id"] == id:
                items["details"]["quantity"] = quantity
                break

    if a == 4:
        print("inventory value")
        value = 0
        for items in products:
            print(items)
            details = items["details"]
            print(details)
            value = value + details["price"] * details["quantity"]

        print(value)

    if a == 5:
        product_list = []

        print("products below 5 stocks")

        for items in products:
            print(items)
            details = items.get("details", 0)
            if details == 0:
                break
            print(details)
            if details.get("quantity", 0) < 5:
                product_list.append(items["details"]["name"])

            continue

        print(product_list)

    if a == 6:
        print("generating sales report")
        print("""___""" * 20)
        print("Name\t|\t price\t|\t quantity")
        print("""___""" * 20)
        for items in products:
            # details = items["details"]
            for k, v in items["details"].items():
                print(str(v) + "\t|\t", end="")
            print("\n")
        print("""___""" * 20)

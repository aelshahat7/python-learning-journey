"""Interactive pharmacy inventory and sales management system."""

import os


products = {
    "Panadol": {
        "price": 35,
        "stock": 20,
    },
    "Vitamin C": {
        "price": 80,
        "stock": 15,
    },
    "Shampoo": {
        "price": 120,
        "stock": 8,
    },
    "Hand Cream": {
        "price": 95,
        "stock": 0,
    },
}

sales = []


def display_inventory(product_data):
    """Return a formatted view of every product and its stock status."""
    header = ["PHARMACY INVENTORY".center(40, "=") + "\n"]

    for product_name, details in product_data.items():
        stock = details["stock"]
        price = details["price"]

        if stock == 0:
            status = "Out Of Stock"
        elif stock > 0:
            status = "Available"
        else:
            status = "Invalid Stock"

        header.append(
            f"Product: {product_name}\n"
            f"Price: {price}\n"
            f"Stock: {stock}\n"
            f"Status: {status}\n"
        )

    return "\n".join(header)


def add_product(product_data, name, price, stock):
    """Add a product or update its price and stock."""
    if price <= 0 or stock < 0:
        return False

    if name not in product_data:
        product_data[name] = {"price": price, "stock": stock}
    else:
        product_data[name]["price"] = price
        product_data[name]["stock"] += stock

    return True


def search_product(product_data, name):
    """Return product details by name, or a not-found message."""
    if name in product_data:
        return product_data[name]
    return "Product Not Found"


def sell_product(product_data, sales_data, name, quantity):
    """Sell a product, update stock, and record the transaction."""
    if name not in product_data:
        return "Product Is Not Available"
    if quantity <= 0:
        return "Invalid Amount"
    if quantity > product_data[name]["stock"]:
        return "Not Enough Amount"

    product_data[name]["stock"] -= quantity
    total = quantity * product_data[name]["price"]
    sales_data.append({
        "product": name,
        "quantity": quantity,
        "unit_price": product_data[name]["price"],
        "total": total,
    })
    return f"Order Placed Successfully, Total={total}"


def get_sales_report(sales_data):
    """Return totals and ticket metrics for completed sales."""
    if not sales_data:
        return {"Message": "No Sales Orders At The Moment !"}

    order_values = [order["total"] for order in sales_data]
    total_sales = sum(order_values)
    average = total_sales / len(sales_data)

    return {
        "Orders Number": len(sales_data),
        "Total Sales": total_sales,
        "Average per Ticket": average,
        "Highest Order": max(order_values),
        "Lowest Order": min(order_values),
    }


def get_inventory_report(product_data):
    """Return total stock, out-of-stock count, and inventory value."""
    zero_stock = []
    total_units_no = 0
    total_price = 0

    for product_name, details in product_data.items():
        stock = details["stock"]
        price = details["price"]
        total_units_no += stock
        total_price += stock * price
        if stock == 0:
            zero_stock.append(product_name)

    return {
        "Total Products": len(product_data),
        "Net Units Available": total_units_no,
        "Out Of Stock Products": len(zero_stock),
        "Net Inventory Price": total_price,
    }


def save_sales_report(sales_data):
    """Write the current sales report to sales_report.txt."""
    folder_path = os.path.dirname(__file__)
    file_path = os.path.join(folder_path, "sales_report.txt")
    sales_report = get_sales_report(sales_data)

    with open(file_path, "w", encoding="utf-8") as report_file:
        for key, value in sales_report.items():
            report_file.write(f"{key} : {value}\n")

    return "Report Saved Successfully !"


def read_sales_report():
    """Read and return the saved sales report."""
    folder_path = os.path.dirname(__file__)
    file_path = os.path.join(folder_path, "sales_report.txt")

    with open(file_path, "r", encoding="utf-8") as report_file:
        sales_report = report_file.read()

    return sales_report


def add_product_from_input():
    """Prompt for product details and add the product to the inventory."""
    name = input("Enter Product Name: ")
    price = int(input("Enter Product Price: "))
    stock = int(input("Enter Stock Amount: "))
    if add_product(products, name, price, stock):
        print(f"Product {name} added successfully!")
    else:
        print(f"Error: {name} is not added")


def main():
    """Run the interactive pharmacy management menu."""
    user_menu = """
========================================
       PHARMACY MANAGEMENT SYSTEM
========================================

1. Display Inventory
2. Add Product
3. Search Product
4. Sell Product
5. Sales Report
6. Inventory Report
7. Save Sales Report
8. Read Sales Report
9. Exit

"""

    while True:
        print(user_menu)
        choice = input("Enter Your Choice: ")

        if choice == "9":
            break
        if choice == "1":
            print(display_inventory(products))
        elif choice == "2":
            add_product_from_input()
        elif choice == "3":
            product_name = input("Enter Product Name: ")
            print(search_product(products, product_name))
        elif choice == "4":
            product_name = input("Enter Product Name: ")
            quantity = int(input("Enter The Amount: "))
            print(sell_product(products, sales, product_name, quantity))
        elif choice == "5":
            print(get_sales_report(sales))
        elif choice == "6":
            print(get_inventory_report(products))
        elif choice == "7":
            print(save_sales_report(sales))
        elif choice == "8":
            print(read_sales_report())
        else:
            print(f"Invalid Choice: {choice}")

    print("Thank You For Using Pharmacy Management System!")


if __name__ == "__main__":
    main()

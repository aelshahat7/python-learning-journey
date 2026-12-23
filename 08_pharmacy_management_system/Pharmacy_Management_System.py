products = {
        "Panadol": {
            "price": 35,
            "stock": 20
        },
        "Vitamin C": {
            "price": 80,
            "stock": 15
        },
        "Shampoo": {
            "price": 120,
            "stock": 8
        },
        "Hand Cream": {
            "price": 95,
            "stock": 0}
        }
sales = []

def display_inventory(products):
        header=["PHARMACY INVENTORY".center(40, "=")+"\n"]
        for name, details in products.items():
            if details["stock"]==0:
                    status="Out Of Stock"
                    
            elif details["stock"]>0:
                    status="Available"
            else:
                status="Invalid Stock"
            header.append(f"Product: {name}\n"
                    f"Price: {details["price"]}\n"
                    f"Stock: {details["stock"]}\n"
                    f"Status: {status}" + "\n") 
        return "\n".join(header)
    
    
def add_product(products, name, price, stock):
    if price<=0:
        return False
    elif stock<0:
        return False
    elif name not in products:
        products[name] = {"price":price, "stock":stock}
        return True
    elif name in products:
        products[name]["price"]=price
        products[name]["stock"]+=stock
        return True

def search_product(products, name):
    for product_name, _ in products.items():
        if name == product_name:
            return products[name]
        
    return "Product Not Found"

def sell_product(products, sales, name, quantity):
    if name not in products:
        return "Product Is Not Available"
    elif quantity <= 0:
            return "Invalid Amount"
    elif quantity > products[name]["stock"]:
        return "Not Enough Amount"
    products[name]["stock"]-=quantity
    total=quantity*products[name]["price"]
    sales.append({
    "product": name,
    "quantity": quantity,
    "unit_price": products[name]["price"],
    "total": total
    })
    return f"Order Placed Successfully, Total={total}"

def get_sales_report(sales):
    total_sales=0
    order_values=[]
    if len(sales)==0:
        return {"Message" : "No Sales Orders At The Moment !"}
    for order in sales:
        total_sales+=order["total"]
        order_values.append(order["total"])       
    highest=max(order_values)
    lowest=min(order_values)
    average=total_sales/len(sales)
    return {"Orders Number" : len(sales),
            "Total Sales" : total_sales,
            "Average per Ticket" : average,
            "Highest Order" : highest,

            "Lowest Order" : lowest}
def get_inventory_report(products):
    zero_stock=[]
    total_units_no=0
    total_price=0
    for product in products:
        total_units_no+=products[product]["stock"]
        total_price+=products[product]["stock"]*products[product]["price"]
        if products[product]["stock"]==0:
            zero_stock.append(product)
    return {"Total Products": len(products),
            "Total Units Available":total_units_no,
            "Out Of Stock Products" : len(zero_stock),
            "Net Inventory Price": total_price
            }
    
    
def save_sales_report(sales):
    import os 
    folder_path=os.path.dirname(__file__)
    file_path=os.path.join(folder_path, "sales_report.txt")
    my_file=open(file_path, "w")
    sales_report=get_sales_report(sales)
    for key, value in sales_report.items():
        my_file.write(f"{key} : {value}\n")   
    my_file.close()
    return "Report Saved Successfully !"
def read_sales_report():
    import os 
    folder_path=os.path.dirname(__file__)
    file_path=os.path.join(folder_path, "sales_report.txt")
    my_file=open(file_path, "r")
    sales_report=my_file.read()
    my_file.close()
    return sales_report
# print(read_sales_report())

user_menu="""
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
    if choice=="9":
        break
    elif choice=="1":
        print(display_inventory(products))
    elif choice=="2":
        name=input("Enter Product Name: ")
        price=input("Enter Product Price: ")
        price=int(price)
        stock=input("Enter Stock Amount: ")
        stock=int(stock)
        if add_product(products, name, price, stock):
            print(f"Product {name} added successfully!")
        else:
            print(f"Error: {name} is not added")
    elif choice=="3":
        print("Search Product")
    elif choice=="4":
        print("Sell Product")
    elif choice=="5":
        print("Sales Report")
    elif choice=="6":
        print("Inventory Report")
    elif choice=="7":
        print("Save Sales Report")
    elif choice=="8":
        print("Read Sales Report")
    else:
        print(f"Invalid Choice: {choice}")
print("Thank You For Using Pharmacy Management System!")    
















# print(sell_product(products, sales, "Panadol", 2))        
# print(sell_product(products, sales, "Shampoo", 2))    
# print(save_sales_report(sales))
# print(sell_product(products, sales, "Panadol", 2))        
# print(sell_product(products, sales, "Shampoo", 2))    
# print(save_sales_report(sales))
    
# print(get_inventory_report(products))
# print(get_sales_report(sales))
       
# print(get_sales_report(sales))
# print(sell_product(products, sales, "Panadol", 2))
# print(sales)
# print(products)
        
    
# print(search_product(products, "Shampoo"))
# print(search_product(products, "Nivea"))
# print(add_product(products, "Panadol", 40, 10))
# print(products["Panadol"])
# print(add_product(products, "Panadol", -10, 5))
# print(products["Panadol"])it 
        

# print(display_inventory(products))
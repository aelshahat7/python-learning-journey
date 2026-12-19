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
# updated_products=products.copy()
# print(updated_products)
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
# print(search_product(products, "Shampoo"))
print(search_product(products, "Nivea"))
# print(add_product(products, "Panadol", 40, 10))
# print(products["Panadol"])
# print(add_product(products, "Panadol", -10, 5))
# print(products["Panadol"])it 
        
    
# print(display_inventory(products))5
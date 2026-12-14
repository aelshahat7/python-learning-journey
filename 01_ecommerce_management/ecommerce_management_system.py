inventory = {
    "Cleanser": {
        "quantity": 10,
        "price": 150
    },
    "Serum": {
        "quantity": 5,
        "price": 300
    },
    "Sunscreen": {
        "quantity": 8,
        "price": 250
    },
    "Moisturizer": {
        "quantity": 0,
        "price": 200
    }
}

orders = []

def add_product(inventory, **product):
    for product_name, details in product.items():
        amount = details["quantity"]
        price = details["price"]
        if amount<=0 or price <=0:
            return None
    for product_name, details in product.items():
        amount = details["quantity"]
        price = details["price"]
        if product_name not in inventory:
                inventory[product_name] = {
                    "quantity": amount,
                    "price": price
                }
        else:
            inventory[product_name]["quantity"]+=amount
            inventory[product_name]["price"]=price
    return inventory
def create_order(inventory, customer, **products):
    if not products:
        return None
    for product, amount in products.items():
        if product not in inventory:
            return None
        if amount > inventory[product]["quantity"]:
            return None
        if amount <=0 :
            return None     
        
    order_total=0
    for product, amount in products.items():
        new_quantity=inventory[product]["quantity"]-amount
        inventory[product]["quantity"]=new_quantity
        order_total+=inventory[product]["price"]*amount
    order=({'Order ID':f"ORD-{len(orders)+1}",
                'Customer Name': customer,
                'Products': products,
                'Total':order_total,
                'Status' : 'Success'
                })
    orders.append(order)
    return order
def cancel_order(order_id):
    for order in orders:
        if order_id==order["Order ID"] :
            if order["Status"]=="Canceled":
                return f"{order_id} is already canceled"
           
            for product, amount in order["Products"].items():
                    
                    if product in inventory:
                        inventory[product]["quantity"]+=amount
            order["Status"]="Canceled"
            return order
    return None
def get_inventory_report(inventory):
    out_of_stock=[]
    total_stock_price=0
    total_number_of_items=0
    for product, details in inventory.items():
        total_stock_price+=details["quantity"]*details["price"]
        total_number_of_items+=details["quantity"]
        if details["quantity"]==0:
            out_of_stock.append(product)        
    return {"Products Number": len(inventory),
            "Total Number of items": total_number_of_items,
            "Out of Stock products" : out_of_stock,
            'Total Stock Price': total_stock_price }
def get_sales_report(orders):
    success_orders=0
    canceled_orders=0
    success_orders_price_total=0
    total_orders=len(orders)

    for order in orders:
        if order["Status"]=="Success":
            success_orders+=1
            success_orders_price_total+=order["Total"]
        elif order["Status"] == "Canceled":
            canceled_orders+=1
    return {"Total Orders":total_orders,
            "Total Success Orders": success_orders,
            "Total Canceled Orders": canceled_orders,
            "Success Orders Price Total" : success_orders_price_total}
result = create_order(
    inventory,
    "Ahmed",
    Cleanser=2,
    Serum=1
)

print(result)
print(inventory)
print(orders)

result = create_order(
    inventory,
    "Mohamed",
    Cleanser=2,
    Moisturizer=1
)

print(result)
print(inventory)
print(orders)

cancel_order("ORD-1")

print(inventory)
print(orders)

add_product(
    inventory,
    Cleanser={"quantity": 5, "price": 170},
    Serum={"quantity": -2, "price": 300}
)

print(inventory)

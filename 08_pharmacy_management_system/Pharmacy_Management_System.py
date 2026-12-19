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
            "stock": 0
        }
    }

    sales = []

    def display_inventory(products):
        header=["PHARMACY INVENTORY".center(40, "=")+"\n"]
        for name, details in products.items():
            if details["stock"]==0:
                    status="Out Of Stock"
                    
            elif details["stock"]>0:
                    status="Available"
            header.append(f"Product: {name}\n"
                    f"Price: {details["price"]}\n"
                    f"Stock: {details["stock"]}\n"
                    f"Status: {status}" + "\n") 
        return "\n".join(header)
    print(display_inventory(products))
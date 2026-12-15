def find_missing_product(products, prices):
        for product in products:
            if product not in prices:
                return product
            
        else:
            return None
       
def calculate_total(products, prices):
            Total=0
            for product in products:
                Total+=prices[product]        
            return Total
def create_order(customer, *products, **prices):
    missing_product = find_missing_product(products, prices)
    if missing_product is not None:
        return f"{missing_product} price is missing"
    

    
    return {
                "Name" :customer,
                "Products_Count": len(products),
                "Products": products,
                "Total": calculate_total(products, prices),
        }       

print(create_order(
    "Ahmed",
    "Cleanser",
    "Serum",
    Cleanser=180,
    Serum=250
))

print(create_order(
    "Ali",
    "Cleanser",
    Cleanser=0
))

print(create_order("Mona"))

print(create_order(
    "Sara",
    "Cleanser",
    "Cleanser",
    "Serum",
    Cleanser=180,
    Serum=250
))

print(create_order(
    "Omar",
    "Toner",
    Cleanser=180
))
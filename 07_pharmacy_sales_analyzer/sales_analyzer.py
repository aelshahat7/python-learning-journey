sales = [120, 250, 400, 150, 80]

delivery_status = [True, False, True, True, False]


def sales_analyzer(sales, delivery_status):
    total_sales = sum(sales)
    mean = round(total_sales / len(sales), 2)
    highest = max(sales)
    lowest = min(sales)
    margin = abs(highest - lowest)
    mean_square = pow(mean, 2)

    if all(delivery_status):
        delivery_result = "100% achieved"
    elif any(delivery_status):
        delivery_percentage = (
            delivery_status.count(True) / len(delivery_status)
        ) * 100
        delivery_result = f"{delivery_percentage}% achieved"
    else:
        delivery_result = "None delivered"

    orders_in_binary = bin(len(sales))
    sales_list_id = id(sales)

    selected_slice = slice(0, 5, 2)
    sampled_sales = sales[selected_slice]

    order_numbers = range(len(sales))
    for number in order_numbers:
        print(number + 1, f"{sales[number]} LE", sep=" : ", end=" | ")
    print()

    return {
        "Total Sales": total_sales,
        "Average per Ticket": mean,
        "Highest Ticket": highest,
        "Lowest Ticket": lowest,
        "Difference between Highest and Lowest": margin,
        "Average Squared": mean_square,
        "Delivery Status": delivery_result,
        "Orders Count in Binary": orders_in_binary,
        "Sales List ID": sales_list_id,
        "Sampled Sales": sampled_sales,
    }


print(sales_analyzer(sales, delivery_status))

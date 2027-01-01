"""Analyze pharmacy sales and delivery results."""

sales = [120, 250, 400, 150, 80]

delivery_status = [True, False, True, True, False]


def sales_analyzer(sales_data, delivery_status):
    """Calculate sales metrics and summarize the delivery completion rate."""
    total_sales = sum(sales_data)
    mean = round(total_sales / len(sales_data), 2)
    highest = max(sales_data)
    lowest = min(sales_data)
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

    orders_in_binary = bin(len(sales_data))
    sales_list_id = id(sales_data)

    selected_slice = slice(0, 5, 2)
    sampled_sales = sales_data[selected_slice]

    for number, sale in enumerate(sales_data, start=1):
        print(number, f"{sale} LE", sep=" : ", end=" | ")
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

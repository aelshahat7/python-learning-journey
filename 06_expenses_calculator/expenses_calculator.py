"""Store, search, delete, and total a collection of expenses."""

expenses = {}


def add_expenses(expenses_data, **items):
    """Add or update expense entries and return the updated dictionary."""
    for item, cost in items.items():
        expenses_data[item] = cost
    return expenses_data


def get_total(expenses_data):
    """Return the sum of all expense values."""
    return sum(expenses_data.values())


def search_expense(expenses_data, name):
    """Return an expense amount, or 'Not Found' when the name is absent."""
    if name in expenses_data:
        return expenses_data[name]
    return "Not Found"


def delete_expense(expenses_data, name):
    """Delete an expense and return True, or return 'Not Found'."""
    if name in expenses_data:
        del expenses_data[name]
        return True
    return "Not Found"


# Add 3 expenses
add_expenses(
    expenses,
    Food=150,
    Transport=50,
    Internet=300,
)

# Print all expenses
print(expenses)

# Get total
print(get_total(expenses))

# Search existing expense
print(search_expense(expenses, "Food"))

# Search missing expense
print(search_expense(expenses, "Rent"))

# Delete existing expense
print(delete_expense(expenses, "Transport"))

# Print total after deletion
print(get_total(expenses))

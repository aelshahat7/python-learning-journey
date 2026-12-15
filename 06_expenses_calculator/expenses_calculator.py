expenses={}
def add_expenses(expenses, **items):
    for item, cost in items.items():
        expenses[item]=cost
    return expenses

def get_total(expenses):

    return sum(expenses.values())

def search_expense(expenses, name):
        if name in expenses:
            return expenses[name]
        else:
            return "Not Found"
def delete_expense(expenses, name):
    if name  in expenses:
        del expenses[name]
        return True
    else:
        return "Not Found"

# Add 3 expenses
add_expenses(
    expenses,
    Food=150,
    Transport=50,
    Internet=300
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
        
    

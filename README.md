# Python Learning Projects

This repository keeps the learner's successful Python submissions only. 

## 1. Ecommerce Management System

Path: `01_ecommerce_management/ecommerce_management_system.py`

A dictionary-based store project containing:

- `add_product`: validates and adds or updates products using `**kwargs`.
- `create_order`: validates all requested products before deducting inventory, calculates the order total, and records the order.
- `cancel_order`: restores the purchased quantities and changes the order status.
- `get_inventory_report`: summarizes product count, stock quantity, out-of-stock products, and stock value.
- `get_sales_report`: summarizes orders and successful sales.


## 2. File Handling Assignment (Lessons 65–68)

Path: `02file_handling/Python/assign.py`

The script combines the four accepted parts of the same assignment in the order they were completed:

1. Create 50 text files; name file 25 `special-text.txt` and leave it empty.
2. Append 50 lines to `txt1.txt` without replacing its original line.
3. Read `txt1.txt` and count lines, words, characters (excluding spaces and newline characters), and occurrences of lowercase `l`.
4. Delete `txt41.txt` through `txt50.txt`.

The directory contains `assign.py`; when Task 1 runs, it creates 50 text files alongside it, so the printed item count is 51 before Task 4 removes ten files.

## 3. Small Verified Exercise

Path: `03_small_verified_exercises/read_file_counts.py`

A short independent exercise written during the final review to read a file and count its lines, words, and lowercase `l` characters.

## 4. Recursive Power Calculator
`04_recursive_power_calculator/recursive_power_calculator.py`

A recursion exercise supporting positive, zero, and negative integer exponents for valid bases. A zero base with a negative exponent is undefined and raises `ZeroDivisionError`.

## 5. Smart Order Processor
`05_smart_order_processor/smart_order_processor.py`

A function-composition exercise using `*args` and `**kwargs` to:
- Detect products without a supplied price.
- Calculate order totals.
- Preserve repeated products in the order total.

## 6. Expenses Calculator
`06_expenses_calculator/expenses_calculator.py`

A small dictionary-based expense tracker with functions to:
- Add expenses.
- Calculate the total.
- Search for an expense.
- Delete an expense.


## Notes

These are learning-stage projects, not production-ready software. The source files are retained as the learner's reviewed submissions; this repository does not claim production hardening, comprehensive input validation, or packaging as installable applications.


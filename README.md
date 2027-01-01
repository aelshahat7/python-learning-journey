# Python Learning Journey

This repository groups the learner's Python work into five main projects. Related practice exercises are kept inside the project they support instead of appearing as separate projects.

## Project Overview

1. [E-Commerce Management](01_ecommerce_management/ecommerce_management_system.py)
2. [File Handling](02_File_handling/Python/assign.py)
3. [Recursive Power Calculator](03_recursive_power_calculator/recursive_power_calculator.py)
4. [Expenses Calculator](04_expenses_calculator/expenses_calculator.py)
5. [Pharmacy Management System](05_pharmacy_management_system/pharmacy_management_system.py)

## 1. E-Commerce Management

Main file: `01_ecommerce_management/ecommerce_management_system.py`

A dictionary-based store project containing:

- `add_product`: validates and adds or updates products using `**kwargs`.
- `create_order`: validates requested products before deducting inventory, calculates the order total, and records the order.
- `cancel_order`: restores purchased quantities and changes the order status.
- `get_inventory_report`: summarizes product count, stock quantity, out-of-stock products, and stock value.
- `get_sales_report`: summarizes orders and successful sales.

Related practice: `01_ecommerce_management/smart_order_processor_exercise.py`

This smaller exercise practices `*args`, `**kwargs`, missing-price validation, and order-total calculation. It is retained as a learning exercise, not counted as a separate main project.

## 2. File Handling

Main file: `02_File_handling/Python/assign.py`

The script combines the four accepted parts of the same assignment in the order they were completed:

1. Create 50 text files; name file 25 `special-text.txt` and leave it empty.
2. Append 50 lines to `txt1.txt` without replacing its original line.
3. Read `txt1.txt` and count lines, words, characters (excluding spaces and newline characters), and occurrences of lowercase `l`.
4. Delete `txt41.txt` through `txt50.txt`.

The separate `read_file_counts.py` exercise was removed because it repeated the reading and counting work already included in Task 3.

## 3. Recursive Power Calculator

Main file: `03_recursive_power_calculator/recursive_power_calculator.py`

A recursion exercise supporting positive, zero, and negative integer exponents for valid bases. A zero base with a negative exponent is undefined and raises `ZeroDivisionError`.

## 4. Expenses Calculator

Main file: `04_expenses_calculator/expenses_calculator.py`

A dictionary-based expense tracker with functions to add expenses, calculate the total, search for an expense, and delete an expense.

## 5. Pharmacy Management System

Main file: `05_pharmacy_management_system/pharmacy_management_system.py`

An interactive, dictionary- and list-based pharmacy management project with a menu-driven interface:

- Displays inventory and stock status.
- Adds new products or updates existing product prices and quantities.
- Searches for products by name.
- Processes sales, checks available stock, deducts sold quantities, and records transactions.
- Generates sales and inventory reports.
- Saves the sales report to `sales_report.txt` and reads the saved report.

Related practice: `05_pharmacy_management_system/sales_analysis_practice.py`

This exercise explores sales metrics and Python built-ins such as `all()`, `any()`, `bin()`, `id()`, `slice()`, and `enumerate()`. It belongs with the pharmacy project because it analyzes the same business area, while remaining a distinct practice exercise.

## Notes

These are learning-stage projects, not production-ready software. The source files are retained as reviewed learning submissions; this repository does not claim production hardening, comprehensive input validation, or packaging as installable applications.

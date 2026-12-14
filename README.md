# Verified Python Learning Projects

This repository keeps the learner's successful Python submissions only. Failed drafts and incomplete attempts have been excluded.

## 1. E-Commerce Management System

Path: `01_ecommerce_management/ecommerce_management_system.py`

A dictionary-based store project containing:

- `add_product`: validates and adds or updates products using `**kwargs`.
- `create_order`: validates all requested products before deducting inventory, calculates the order total, and records the order.
- `cancel_order`: restores the purchased quantities and changes the order status.
- `get_inventory_report`: summarizes product count, stock quantity, out-of-stock products, and stock value.
- `get_sales_report`: summarizes orders and successful sales.

This is the learner's latest full submitted version that was reviewed as correct for the assignment requirements at that stage. It intentionally retains the submitted design that uses the global `orders` and `inventory` variables in parts of the program.

## 2. Elzero File Handling Assignment (Lessons 65–68)

Path: `02_elzero_file_handling/Python/assign.py`

The script combines the four accepted parts of the same assignment in the order they were completed:

1. Create 50 text files; name file 25 `special-text.txt` and leave it empty.
2. Append 50 lines to `txt1.txt` without replacing its original line.
3. Read `txt1.txt` and count lines, words, characters (excluding spaces and newline characters), and occurrences of lowercase `l`.
4. Delete `txt41.txt` through `txt50.txt`.

The directory contains `assign.py`; when Task 1 runs, it creates 50 text files alongside it, so the printed item count is 51 before Task 4 removes ten files.

## 3. Small Verified Exercise

Path: `03_small_verified_exercises/read_file_counts.py`

A short independent exercise written during the final review to read a file and count its lines, words, and lowercase `l` characters.

## Important notes

- The file-handling script is assembled from the learner's accepted code snippets in their correct execution order. The redundant first creation of `txt1.txt` was omitted because the loop already creates that file.
- The corrected newline literals (`"\n"`) are used in the append task, matching the corrected code shown later in the learner's editor.
- The archive does not include earlier projects such as Expense Manager, the separate Inventory Manager, Sales Report Generator, Order Management exercises, or recursion/function practice. Those projects are mentioned in the learning history, but their complete original source code is not available in the current accessible record. Their code has not been fabricated or attributed to the learner.

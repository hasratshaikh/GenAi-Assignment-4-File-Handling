Name: Hasrat Shaikh

Assignment 4: File Handling (Read, Write, Append, Modes)

task1_write_sales.py     - writes sales_data.txt (w mode), reopens and prints; extra: comma-separated file
task2_read_file.py       - read(), readline(), readlines() -> list of integers
task3_append_sales.py    - appends 5000, 2500, 1700 (a mode), prints file + line count
task4_summary_report.py  - total / highest / lowest / average sale from sales_data.txt
task5_product_info.py    - asks for 3 products + prices, writes products.txt as "Name | Price"
task6_read_file_safely.py- asks for a filename, uses os.path.exists() before reading
task7_export_discounts.py- dictionary of prices -> discount_report.txt (+ summary)

Run Task 1 first (creates sales_data.txt), then the others in any order.
(Task 1 recreates sales_data.txt from scratch each time it runs.)
No pandas, csv module or external libraries are used; all files use with open().

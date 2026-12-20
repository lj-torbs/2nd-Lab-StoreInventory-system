**Explanation of inventory_summary(items)**

Task 1: Bug Hunt (task1_bughunt.py)

This is the file with the inventory_summary() function. It determines the sum of all units, total value of the stock, and also the number of products which are out of stock.

def inventory_summary(items) –Makes a function that takes a list of inventory items as an argument.
units = 0 – Sets the total amount to zero.
value = 0 – sets the total stock value to its initial value.
out = 0 – sets up the counter for items of stock.
for item in items – goes through each item in the inventory.
units += item["qty"] – adds each item's quantity.
value += item["price"] * item["qty"] – determines the stock value and adds it.
if item["qty"] == 0 – determines whether a product is out of stock.
out += 1 – counts the item that is out of stock.
return units, round(value, 2), outs – gives back the number of out-of-stock items, stock value, and total units.

Task 2: Functions (task2_functions.py)

This file contains 4 functions which do calculations using the inventory system. This file helps to format the price, calculate the price with discount, compute the shipping cost based on weight, and generate codes of products using the name of the item, category, and serial number.

format_price() – Prices are formatted using two decimal places, commas, and a peso sign.
unit_price() – determines the cost of a single item after membership and quantity discounts.
shipping_fee() – Determines the shipping cost based on the item's weight and the need for fast delivery.
make_sku() – Uses the product name, category, and number to make a product code.

Task 3: Lists (task3_lists.py)

This document comprises five functions which help in organizing and managing inventory data using lists and dictionaries. It also helps in identifying the products which have low stock, categorizing them, finding the most valuable products, creating a plan for restocking, and calculating the stock value of each category.

low_stock()	- Finds items that are in short supply and sorts them.
by_category() - Sorts the names of items by category in alphabetical order.
most_valuable()	- Finds the items that are worth the most in stock.
restock_plan() - Calculates how many units are needed to reach the target.
category_totals() - Calculates the total stock value for each category.

Task 4: Loops (task4_loops.py)

This file contains a program to manage stocks using loops, dictionaries and conditional statements. It allows users to control inventory by using different commands.

ADD Adds a new item to inventory.
SELL Sell items, decreasing the amount available.
RESTOCK Add more quantity to an existing item.
REPORT Shows all inventory items and total stock value.
QUIT Ends program execution.
while True Repeats the program until the user types QUIT.
if / elif / else Checks what command the user has entered.
input() Takes commands from the user.

Task 5: Main Program (task5_program.py)

This file is used to process the order of the user by using different functions, dictionary, loop, and conditionals. This file first reads the stock of the inventory and the orders of the customer it will verify if the required stock exists in the inventory, and it will calculate the total amount including quantity discount. Then, it updates the stock after processing each order and prints the rejected orders.

format_price()	Displays the amount using the pesos symbol, commas, and two decimal places.
unit_price()	Returns the price per unit of an item considering quantity discounts.
order_processor()	Inputs the inventory and orders, checks the availability of the products, and processes the accepted orders.
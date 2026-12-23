# Task 5: Order processor (15 points)
#
# Combine your work from Tasks 2 to 4 into one program. Copy and paste the functions you need from
# your own earlier files (format_price and the discount part of unit_price are a good start).
#
# Input (use input()):
#     line 1:          K, the number of stock items
#     next K lines:    sku,name,qty,price          for example   BK-001,Python Book,12,450.00
#     next line:       M, the number of orders
#     next M lines:    sku,qty                     for example   bk-001,2
# Names have no commas. SKUs in orders can be in any capitalisation.
#
# Process the orders in order. Stock goes down after every accepted order, so a later order can fail.
# For every order print ONE line:
#     accepted:                       OK BK-001 Python Book x2 = P900.00
#         The line amount is unit_price(price, qty) x qty, rounded to 2 decimals, using the discount tiers
#         from Task 2 (50 or more: 20% off, 10 to 49: 10% off, no member discount here).
#     SKU not in stock list:          REJECTED XX-999: unknown SKU
#     qty more than what is left:     REJECTED EL-002: only 2 left
#
# After the orders print:
#     ---
#     Accepted: 3 Rejected: 1
#     Revenue: P2,212.50
#     Remaining stock:
#     BK-001 Python Book: 10          (one line per item, sorted by SKU, including items at 0)
#
# RULE: never put text inside input(). The tests type the answers for you and compare your printed lines.

# TODO: write your program below

# Function to format the price with a peso sign, comma separator, and 2 decimal places
def format_price(amount):
    return "P{:,.2f}".format(amount)


# Function to calculate the unit price based on the quantity ordered
def unit_price(base, qty):
    price = base  # Start with the original price

    # Apply a 20% discount if the quantity is 50 or more
    if qty >= 50:
        price = price * 0.80

    # Apply a 10% discount if the quantity is 10 or more
    elif qty >= 10:
        price = price * 0.90

    # Return the discounted or original price
    return price


# Dictionary to store all items and their information
items = {}

# Ask the user how many items will be added
k = int(input())

# Loop through each item to get its details
for i in range(k):
    line = input()  # Read the item information
    parts = line.split(",")  # Separate the information using commas

    # Get the SKU, name, quantity, and price
    sku = parts[0].strip().upper()  # Remove spaces and convert SKU to uppercase
    name = parts[1].strip()  # Remove unnecessary spaces from the name
    qty = int(parts[2].strip())  # Convert quantity into an integer
    price = float(parts[3].strip())  # Convert price into a decimal number

    # Store the item details inside the dictionary using SKU as the key
    items[sku] = {
        "name": name,
        "qty": qty,
        "price": price
    }


# Ask how many customer orders will be processed
m = int(input())

# Initialize counters and total revenue
accepted = 0  # Number of successfully processed orders
rejected = 0  # Number of rejected orders
revenue = 0  # Total money earned from accepted orders


# Loop through each customer order
for i in range(m):
    line = input()  # Read the customer's order
    parts = line.split(",")  # Separate SKU and quantity

    # Get the SKU and requested quantity
    sku = parts[0].strip().upper()
    qty = int(parts[1].strip())

    # Check if the requested SKU exists in the items dictionary
    if sku not in items:
        print("REJECTED", sku + ":", "unknown SKU")
        rejected += 1  # Increase the rejected order counter

    # Check if the item is out of stock or the requested quantity exceeds available stock
    elif items[sku]["qty"] == 0 or qty > items[sku]["qty"]:
        print("REJECTED", sku + ":",
              "only", items[sku]["qty"], "left")
        rejected += 1  # Increase the rejected order counter

    # If the SKU exists and enough stock is available, process the order
    else:
        name = items[sku]["name"]  # Get the item's name
        price = items[sku]["price"]  # Get the item's original price

        # Calculate the total price after applying the discount
        total = round(unit_price(price, qty) * qty, 2)

        # Subtract the ordered quantity from the available stock
        items[sku]["qty"] -= qty

        # Display the successful order and its total price
        print("OK", sku, name,
              "x" + str(qty), "=", format_price(total))

        # Update the accepted order counter and total revenue
        accepted += 1
        revenue += total


# Print a separator before displaying the summary
print("---")

# Display the total number of accepted and rejected orders
print("Accepted:", accepted, "Rejected:", rejected)

# Display the total revenue formatted as Philippine pesos
print("Revenue:", format_price(round(revenue, 2)))

# Display the remaining stock of each item
print("Remaining stock:")

# Sort the SKU codes alphabetically before displaying the items
for sku in sorted(items):
    # Print the SKU, item name, and remaining quantity
    print(sku, items[sku]["name"] + ":", items[sku]["qty"])
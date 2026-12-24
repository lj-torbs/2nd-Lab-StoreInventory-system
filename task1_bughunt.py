# Task 1: Bug hunt (10 points)
#
# inventory_summary(items) must return three things for a list of items:
#     (total units, total stock value, number of out-of-stock items)
# Each item is a dictionary like {"sku": "BK-001", "name": "Atlas", "qty": 3, "price": 300.0, "category": "Books"}.
#   total units        = the qty of all items added together
#   total stock value  = price x qty for every item, added together, rounded to 2 decimals
#   out-of-stock items = how many items have qty equal to 0
#
# The function below was written by a tired classmate and it gives wrong answers.
# There are THREE mistakes. Run the tests, find them all, and fix them.
# Keep the function name and its parameter. Do not call input() in this file.
#
# Your commit message must say what the bugs were (example: "Fix inventory_summary bugs: ...").

def inventory_summary(items):
    units = 0       # Stores the total quantity of all items
    value = 0.0     # Stores the total stock value
    out = 0         # Counts the out-of-stock items

    for item in items:
        qty = item["qty"]  # Gets the quantity of the current item

        units += qty
        # Adds the item's quantity to the total units

        value += item["price"] * qty
        # Multiplies price by quantity and adds it to the total value

        if qty == 0:
            out += 1
            # Counts the item if its quantity is zero

    return units, round(value, 2), out
    pass
    # Returns total units, stock value rounded to 2 decimals, and out-of-stock count

#TEST
if __name__ == "__main__":
    items = [
        {"sku": "EL-001", "name": "Laptop", "qty": 5,
         "price": 25000.0, "category": "Electronics"},
        {"sku": "EL-002", "name": "Mouse", "qty": 10,
         "price": 500.0, "category": "Electronics"},
        {"sku": "OF-001", "name": "Notebook", "qty": 20,
         "price": 50.0, "category": "Office Supplies"},
    ]

    print(inventory_summary(items))
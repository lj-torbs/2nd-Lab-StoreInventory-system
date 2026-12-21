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
    units = 0
    value = 0
    out = 0
    for item in items:
        qty = item["qty"]
        units += qty
        value += item["price"] * qty
        if qty == 0:
            out += 1
    return units, round(value, 2), out

if __name__ == "__main__":
    sample_items = [
        {"sku": "BK-001", "name": "Atlas", "qty": 3, "price": 300.0, "category": "Books"},
        {"sku": "PN-002", "name": "Pen", "qty": 0, "price": 25.5, "category": "Office"},
        {"sku": "NB-003", "name": "Notebook", "qty": 2, "price": 120.0, "category": "Books"},
    ]
    assert inventory_summary(sample_items) == (5, 1140.0, 1)
    assert inventory_summary([]) == (0, 0.0, 0)
    print("All tests passed!")
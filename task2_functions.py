# Task 2: Functions (15 points)
#
# Write the four functions below. Keep the names and the parameters exactly as shown.
# Each function must RETURN its answer (do not print it). Do not call input() in this file.
# If you want to try your functions, put the test code under:   if __name__ == "__main__":
#
# 1. format_price(amount)
#      Money with a P, thousands commas and 2 decimals: format_price(1250.5) returns "P1,250.50"
#
# 2. unit_price(base, qty, member=False)
#      The price of ONE item after discounts, rounded to 2 decimals.
#        qty 50 or more -> 20% off     qty 10 to 49 -> 10% off     qty below 10 -> no discount
#      If member is True, take a further 5% off the already discounted price.
#      Example: unit_price(100, 10, member=True) returns 85.5
#
# 3. shipping_fee(weight_kg, express=False)
#      The first kilogram costs 80. Every extra kilogram, or part of one, costs 25 more.
#      (3 kg = 80 + 2 x 25. 1.2 kg = 80 + 1 x 25.) The fee never goes above 300.
#      If express is True, double the fee AFTER the 300 limit. Weight is never below 0.1.
#
# 4. make_sku(name, category, number)
#      make_sku("wireless mouse", "Computer Accessories", 7) returns "COM-WM-007"
#      That is: first 3 letters of the category in capitals, a dash, the first letter of every word of
#      the name in capitals, a dash, and the number padded with zeros to 3 digits.
#      The inputs can have extra spaces: "  usb c  cable " has three words.


def format_price(amount):
    return f"P{amount:,.2f}"


def unit_price(base, qty, member=False):
    if qty >= 50:
       price = base * 0.80
    elif qty >= 10:
       price = base * 0.90
    else:
        price = float(base)

    if member:
        price *= 0.95

    return round(price, 2)    

def shipping_fee(weight_kg, express=False):
    if weight_kg <= 1:
        fee = 80
    else:
       
        extra_kg = -int(-(weight_kg - 1) // 1)
        fee = 80 + extra_kg * 25

    fee = min(fee, 300)

    if express:
        fee *= 2

    return fee

    

def make_sku(name, category, number):
    cat_prefix = "".join(category.split())[:3].upper()
    
    initials = "".join(word[0].upper() for word in name.split())
    
    return f"{cat_prefix}-{initials}-{number:03d}"

if __name__ == "__main__":
    assert format_price(1250.5) == "P1,250.50"
    assert format_price(0) == "P0.00"

    assert unit_price(100, 10, member=True) == 85.5
    assert unit_price(100, 50) == 80.0
    assert unit_price(100, 5, member=True) == 95.0

    assert shipping_fee(0.5) == 80
    assert shipping_fee(1.2) == 105
    assert shipping_fee(3) == 130
    assert shipping_fee(20) == 300
    assert shipping_fee(20, express=True) == 600

    assert make_sku("wireless mouse", "Computer Accessories", 7) == "COM-WM-007"
    assert make_sku("  usb c  cable ", "  peripherals ", 42) == "PER-UCC-042"
    print("All tests passed!")
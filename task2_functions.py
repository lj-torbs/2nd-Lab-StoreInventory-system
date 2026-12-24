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
    pass
    # Adds P, commas for thousands, and 2 decimal places


def unit_price(base, qty, member=False):
    if qty >= 50:
        base *= 0.80
        # Gives 20% discount for 50 or more items

    elif qty >= 10:
        base *= 0.90
        # Gives 10% discount for 10 to 49 items

    if member:
        base *= 0.95
        # Gives an additional 5% discount to members

    return round(base, 2)
    pass
    # Returns the final price rounded to 2 decimal places


def shipping_fee(weight_kg, express=False):
    if weight_kg <= 1:
        fee = 80
        # Charges 80 for the first kilogram

    else:
        extra_kg = int(weight_kg - 1)

        if weight_kg - 1 > extra_kg:
            extra_kg += 1
            # Adds another kilogram if there is a remaining fraction

        fee = 80 + (extra_kg * 25)
        # Adds 25 for every extra kilogram

    fee = min(fee, 300)
    # Makes sure the regular shipping fee does not exceed 300

    if express:
        fee *= 2
        # Doubles the fee if express shipping is selected

    return fee
    pass
    # Returns the final shipping fee


def make_sku(name, category, number):
    category_code = category.strip()[:3].upper()
    # Gets the first 3 letters of the category in uppercase

    words = name.split()
    # Separates the name into individual words

    name_code = ""

    for word in words:
        name_code += word[0].upper()
        # Gets the first letter of each word

    return f"{category_code}-{name_code}-{number:03d}"
    pass
    # Combines the category, name initials, and 3-digit number


if __name__ == "__main__":
    print(format_price(1250.5))
    print(unit_price(100, 10, member=True))
    print(shipping_fee(3))
    print(shipping_fee(1.2))
    print(make_sku("wireless mouse", "Computer Accessories", 7))
    # Tests the four functions and displays their results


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
    # Format the amount as Philippine Peso with a comma separator
    # and exactly two decimal places
    return "P{:,.2f}".format(amount)


def unit_price(base, qty, member=False):
    # Start with the original base price
    price = base

    # Apply a 20% discount if the quantity is 50 or more
    if qty >= 50:
        price = price * 0.80

    # Apply a 10% discount if the quantity is 10 or more
    elif qty >= 10:
        price = price * 0.90

    # Apply an additional 5% discount for members
    if member:
        price = price * 0.95

    # Round the final price to two decimal places
    return round(price, 2)


def shipping_fee(weight_kg, express=False):
    # Set the shipping fee to P80 for packages weighing 1 kg or less
    if weight_kg <= 1:
        fee = 80
    else:
        # Get the whole number part of the package weight
        extra = int(weight_kg)

        # Round up if the weight has a decimal part
        if weight_kg > extra:
            extra = extra + 1

        # Add P25 for every additional kilogram after the first kg
        fee = 80 + (extra - 1) * 25

    # Limit the regular shipping fee to a maximum of P300
    if fee > 300:
        fee = 300

    # Double the shipping fee if express delivery is selected
    if express:
        fee = fee * 2

    # Return the final shipping fee
    return fee


def make_sku(name, category, number):
    # Get the first three letters of the category and convert them to uppercase
    category_code = category.strip()[:3].upper()

    # Split the product name into individual words
    words = name.split()

    # Initialize an empty string for the product initials
    initials = ""

    # Get the first letter of each word and convert it to uppercase
    for word in words:
        initials = initials + word[0].upper()

    # Convert the product number to a string and add leading zeros
    # until it contains at least three digits
    number_code = str(number).zfill(3)

    # Combine the category code, product initials, and number
    # to create the final SKU (Stock Keeping Unit)
    return category_code + "-" + initials + "-" + number_code

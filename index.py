def calculate_discount(price, discount_percent):
    """Calculate final price after discount if discount >= 20%, else return original price."""
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        return price - discount_amount
    else:
        return price


# Prompt user for input
try:
    price = float(input("Enter the original price: "))
    discount_percent = float(input("Enter the discount percentage: "))

    final_price = calculate_discount(price, discount_percent)
    print(f"The final price is: {final_price:.2f}")
except ValueError:
    print("Invalid input! Please enter numbers for price and discount.")

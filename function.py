def calculate_discount(price, discount_percent):
    discount_amount = (discount_percent / 100) * price
    if discount_percent >= 20:
        final_price = price - discount_amount
        return final_price
    else:
        return price
    price = float(input("Enter the price: "))
    discount_amount = float(input("Enter the discount percent: "))
    final_price = calculate_discount(price, discount_amount)
    print("The final price after discount is:", final_price)
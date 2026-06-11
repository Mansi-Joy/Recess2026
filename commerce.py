def calculate_final_price(subtotal, discount_code=None, tax_rate=0.0):
    # Define valid discount codes and their corresponding discount percentages
    valid_discount_codes = {
        'SAVE10': 0.10,
        'SAVE20': 0.20,
        'SAVE30': 0.30
    }
    
    # Check if the provided discount code is valid
    if discount_code in valid_discount_codes:
        discount_percentage = valid_discount_codes[discount_code]
        discount_amount = subtotal * discount_percentage
    else:
        discount_amount = 0.0
    
    # Calculate the price after applying the discount
    price_after_discount = subtotal - discount_amount
    
    # Calculate the tax amount based on the price after discount
    tax_amount = price_after_discount * tax_rate
    
    # Calculate the final price by adding the tax to the price after discount
    final_price = price_after_discount + tax_amount
    
    # Print a detailed breakdown of the final price calculation
    print("Receipt:")
    print(f"Original Subtotal: ${subtotal:.2f}")
    print(f"Discount Applied: ${discount_amount:.2f}")
    print(f"Price After Discount: ${price_after_discount:.2f}")
    print(f"Tax Amount: ${tax_amount:.2f}")
    print(f"Final Price: ${final_price:.2f}")
    
    return final_price
# Example usage
subtotal = 100.00
discount_code = 'SAVE20'
tax_rate = 0.07
calculate_final_price(subtotal, discount_code, tax_rate)

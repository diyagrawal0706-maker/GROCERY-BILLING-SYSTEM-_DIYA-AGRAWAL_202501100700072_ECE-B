


# Grocery Store Billing System
# Case Study 1

print("----- Grocery Store Billing System -----")

total = 0  # Variable to store total cost

# Loop to take input for 5 items
for i in range(1, 6):
    print(f"\nItem {i}")
    
    price = float(input("Enter price of item: Rs. "))
    quantity = int(input("Enter quantity: "))
    
    item_total = price * quantity
    total += item_total   # Add to total

# Display original total
print("\n-----------------------------")
print(f"Original Total Amount: Rs. {total:.2f}")

discount = 0

# Apply 10% discount if total > 100
if total > 100:
    discount = total * 0.10
    print(f"Discount (10%): Rs. {discount:.2f}")
else:
    print("No discount applied.")

# Final payable amount
final_amount = total - discount

print(f"Final Payable Amount: Rs. {final_amount:.2f}")
print("-----------------------------")
print("Thank you for shopping!") 




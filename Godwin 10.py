def calculate_subtotals(receipt):
    return [item[1] * item[2] for item in receipt]

def apply_tax(receipt, food_categories):
    total_tax = 0.0
    for item in receipt:
        name, qty, price, category = item
        if category not in food_categories:
            total_tax += (qty * price) * 0.075
    return total_tax

def find_expensive_items(receipt, threshold=5000):
    expensive = []
    for item in receipt:
        if item[2] > threshold:
            expensive.append(item[0])
    return expensive

def generate_receipt_report(receipt, trip_name="SHOPPING TRIP"):
    food_cats = ["Food", "Groceries", "Beverages"]
    
    print(f"\n {trip_name} ")
    print(f"{'Item':<15}{'Qty':<6}{'Price':<10}{'Subtotal':<10}{'Category':<12}")
    print(" ")
    
    gross_total = 0
    category_totals = {}
    
    for item in receipt:
        name, qty, price, category = item
        subtotal = qty * price
        gross_total += subtotal
        
        category_totals[category] = category_totals.get(category, 0) + subtotal
        print(f"{name:<15}{qty:<6}{price:<10.2f}{subtotal:<10.2f}{category:<12}") 
    print(" ")

    tax = apply_tax(receipt, food_cats)
    final_total = gross_total + tax
    
    most_expensive_cat = max(category_totals, key=category_totals.get) if category_totals else "None"
    
    print(f"Subtotal:                 {gross_total:.2f}")
    print(f"7.5% VAT (Non-Food):     {tax:.2f}")
    print(f"GRAND TOTAL:              {final_total:.2f}")
    print(" ")
    print(f"Unique Categories:        {len(category_totals)}")
    print(f"Top Spending Category:    {most_expensive_cat}")
    
    expensive_stuff = find_expensive_items(receipt, threshold=5000)
    if expensive_stuff:
        print(f"Luxury Items (>5000):     {', '.join(expensive_stuff)}")    
    print("\n")
    return final_total

trip_1_receipt = [
    ("Bread", 2, 450, "Food"),
    ("Milk", 1, 1200, "Food"),
    ("Shampoo", 1, 3500, "Cosmetics"),
    ("Soda 6-pack", 2, 2500, "Beverages")
]
trip_2_receipt = [
    ("Eggs Crates", 3, 3200, "Food"),
    ("Coffee Maker", 1, 25000, "Electronics"),
    ("Bed Sheets", 2, 6000, "Home Goods"),
    ("Apples 1kg", 1, 1800, "Food")
]
total_1 = generate_receipt_report(trip_1_receipt, "TRIP 1: WEEKLY GROCERIES")
total_2 = generate_receipt_report(trip_2_receipt, "TRIP 2: HOME RESTOCK")

print("=== FINAL COMPARISON ===")
if total_1 > total_2:
    print(f"You spent more on Trip 1 by {total_1 - total_2:.2f}!")
elif total_2 > total_1:
    print(f"You spent more on Trip 2 by {total_2 - total_1:.2f}!")
else:
    print("Wow! Both trips cost exactly the same amount.")
print(" ")
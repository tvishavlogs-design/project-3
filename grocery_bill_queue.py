num_customers = int(input("Enter the number of customers in the queue: "))
customer_totals = []

for customer in range(1, num_customers + 1):
    print(f"\n--- Customer {customer} ---")
    num_items = int(input(f"How many items are in Customer {customer}'s basket? "))
    
    total_bill = 0.0
    
    for item in range(1, num_items + 1):
        price = float(input(f"Enter price for item {item}: $"))
        
        if price <= 0:
            print("Invalid price! Skipping this entry.")
            continue
            
        total_bill += price
        
    customer_totals.append(total_bill)
    print(f"Total for Customer {customer}: ${total_bill:.2f}")

print("\n==========================")
print("   DAILY BILLING REPORT   ")
print("==========================")

for i in range(len(customer_totals)):
    stars = ""
    for _ in range(int(customer_totals[i])):
        stars += "*"
    print(f"Customer {i + 1}: ${customer_totals[i]:.2f} | {stars}")

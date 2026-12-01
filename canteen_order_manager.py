orders = []

for ordering in range(1,6):
    orders.append(str(input(f"Enter order {ordering}: ")))

original_orders = orders
print(f"Original orders: {original_orders}")

additional_orderings = orders.append(str(input("Enter additional order: ")))
print(f"Updated orders: {orders}")

enter_the_priority = str(input("Enter priority order: "))
priority = orders.insert(0,enter_the_priority)
print(f"Updated orders: {orders}")

searching = str(input("Search for an order here: "))
count = orders.count(searching)
index = orders.index(searching)

print(f"Number of occurrences: {count}")
print(f"First Index: {index}")

cancellation = str(input("Enter order to cancel: "))
orders.remove(cancellation)
print(f"Updated orders: {orders}")
print(f"Last order removed: {cancellation}")

print("====FINAL ORDER REPORT====")
print(f"Orders: {orders}")
print(f"Total Remaining Orders: {len(orders)}")





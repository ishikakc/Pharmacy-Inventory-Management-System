
inventory = [
    [1, "Paracetamol", 10.0, 100],
    [2, "Dolopar Tab", 20.0, 50],
    [3, "Cough Syrup", 50.0, 80]
]

def show_inventory():
    print("\n--- Inventory Report ---")
    print(f"{'ID':<5}{'Name':<20}{'Price':<10}{'Quantity':<10}")
    print("-" * 50)
    for p in inventory:
        print(f"{p[0]:<5}{p[1]:<20}{p[2]:<10.2f}{p[3]:<10}")
    print("-" * 50)


ledger = [] 

def add_ledger(action, product, qty):
    ledger.append({"action": action, "product": product, "qty": qty})

def show_ledger():
    print("\n--- Transaction Ledger ---")
    print(f"{'Action':<10}{'Product':<20}{'Quantity':<10}")
    print("-" * 45)
    if not ledger:
        print("No transactions yet.")
    else:
        for t in ledger:
            print(f"{t['action']:<10}{t['product']:<20}{t['qty']:<10}")
    print("-" * 45)


orders = []  

def add_order(order):
    orders.append(order)

def process_order():
    if orders:
        return orders.pop(0)  
    else:
        return None

def show_orders():
    print("\n--- Orders Queue ---")
    if not orders:
        print("No orders in queue.")
    else:
        for i, o in enumerate(orders, 1):
            print(f"{i}. {o}")

backorders = [] 
def add_backorder(priority, product):
    backorders.append((priority, product))
  
    backorders.sort(key=lambda x: x[0])

def process_backorder():
    if backorders:
        return backorders.pop(0) 
    else:
        return None

def show_backorders():
    print("\n--- Backorders (Priority Queue) ---")
    if not backorders:
        print("No backorders.")
    else:
        for b in backorders:
            print(f"Priority {b[0]} - {b[1]}")

delivery_stack = []

def load_truck(item):
    delivery_stack.append(item)

def unload_truck():
    if delivery_stack:
        return delivery_stack.pop()
    else:
        return None

def show_truck():
    print("\n--- Delivery Truck (Stack) ---")
    if not delivery_stack:
        print("Truck is empty.")
    else:
        for i, item in enumerate(reversed(delivery_stack), 1):
            print(f"{i}. {item}")

composite_products = {
    "Cold Relief Kit": [("Paracetamol", 2), ("Cough Syrup", 1)],
    "Flu Combo": [("Cold Relief Kit", 1), ("Dolopar Tab", 2)]
}

def get_price(product_name):
    for item in inventory:
        if item[1] == product_name:
            return item[2]
    return None

def calculate_cost(product_name):
    # Base case: simple product
    price = get_price(product_name)
    if price is not None:
        return price
    # Recursive case: composite product
    if product_name in composite_products:
        total = 0
        for part, qty in composite_products[product_name]:
            total += calculate_cost(part) * qty
        return total
    # Not found
    return 0



def main():
    while True:
        print("\n--- Pharmacy Inventory Management ---")
        print("1. Show Inventory")
        print("2. Add Stock")
        print("3. Sell Item")
        print("4. Show Ledger")
        print("5. Add Order (Queue)")
        print("6. Process Order")
        print("7. Show Orders")
        print("8. Add Backorder (Priority Queue)")
        print("9. Process Backorder")
        print("10. Show Backorders")
        print("11. Load Truck (Stack)")
        print("12. Unload Truck")
        print("13. Show Truck")
        print("14. Calculate Composite Product Cost")
        print("15. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            show_inventory()
        elif choice == "2":
            pid = int(input("Product ID: "))
            qty = int(input("Quantity: "))
            for p in inventory:
                if p[0] == pid:
                    p[3] += qty
                    add_ledger("ADD", p[1], qty)
                    print("Stock added.")
                    break
            else:
                print("Product not found.")
        elif choice == "3":
            pid = int(input("Product ID: "))
            qty = int(input("Quantity: "))
            for p in inventory:
                if p[0] == pid:
                    if p[3] >= qty:
                        p[3] -= qty
                        add_ledger("SELL", p[1], qty)
                        print("Item sold.")
                    else:
                        print("Not enough stock.")
                    break
            else:
                print("Product not found.")
        elif choice == "4":
            show_ledger()
        elif choice == "5":
            o = input("Enter order: ")
            add_order(o)
            print("Order added.")
        elif choice == "6":
            o = process_order()
            print("Processed:", o if o else "No orders.")
        elif choice == "7":
            show_orders()
        elif choice == "8":
            product = input("Enter backorder item: ")
            priority = int(input("Priority (smaller = higher): "))
            add_backorder(priority, product)
            print("Backorder added.")
        elif choice == "9":
            b = process_backorder()
            print("Processed:", b if b else "No backorders.")
        elif choice == "10":
            show_backorders()
        elif choice == "11":
            item = input("Enter item to load: ")
            load_truck(item)
            print("Loaded onto truck.")
        elif choice == "12":
            item = unload_truck()
            print("Unloaded:", item if item else "Truck empty.")
        elif choice == "13":
            show_truck()
        elif choice == "14":
            name = input("Enter composite product name: ")
            cost = calculate_cost(name)
            if cost > 0:
                print(f"Total cost of {name}: {cost}")
            else:
                print("Product not found or not composite.")

        elif choice == "15":
            print("Exiting...Goodbye!!!")
            break
        else:
            print("Invalid choice!")

main()

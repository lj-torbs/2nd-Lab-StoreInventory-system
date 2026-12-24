def show_low_stock(threshold=5):
    print(f"\n--- Low Stock Items (<= {threshold}) ---")
    any_low = False
    for name, info in inventory.items():
        if info["qty"] <= threshold:
            print(f"{name} - Only {info['qty']} left (P{info['price']:.2f})")
            any_low = True
    if not any_low:
        print("All items have sufficient stock.")

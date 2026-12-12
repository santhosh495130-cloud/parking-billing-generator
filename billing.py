RATES = {"car": 30, "bike": 10}   # Rs per hour
GST = 0.18
SERVICE_CHARGE = 5


def calculate_bill(items):
    """items is a list of (vehicle_type, hours, quantity)."""
    subtotal = round(sum(RATES[v] * h * q for v, h, q in items), 2)
    tax = round(subtotal * GST, 2)
    total = round(subtotal + tax + SERVICE_CHARGE, 2)
    return subtotal, tax, total


def print_bill(items):
    subtotal, tax, total = calculate_bill(items)
    print("\n" + "=" * 44)
    print(f"{'PARKING BILL':^44}")
    print("=" * 44)
    print(f"{'Vehicle':<10}{'Hours':>7}{'Qty':>6}{'Rate':>9}{'Amount':>12}")
    print("-" * 44)
    for v, h, q in items:
        print(f"{v.title():<10}{h:>7}{q:>6}{RATES[v]:>9.2f}{RATES[v] * h * q:>12.2f}")
    print("-" * 44)
    print(f"{'Subtotal':<32}{subtotal:>12.2f}")
    print(f"{'GST (18%)':<32}{tax:>12.2f}")
    print(f"{'Service charge':<32}{SERVICE_CHARGE:>12.2f}")
    print(f"{'TOTAL (Rs)':<32}{total:>12.2f}")
    print("=" * 44)
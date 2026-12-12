import math
from datetime import datetime

from billing import RATES, print_bill

FILE = "parking.txt"
SLOTS = {"car": 20, "bike": 40}
TIME_FORMAT = "%Y-%m-%d %H:%M"


def load_records():
    """Each line: number,type,entry_time,exit_time (exit empty if parked)."""
    try:
        with open(FILE) as f:
            return [line.strip().split(",") for line in f if line.strip()]
    except FileNotFoundError:
        return []


def save_records(records):
    with open(FILE, "w") as f:
        for r in records:
            f.write(",".join(r) + "\n")


def free_slots(records, vtype):
    used = sum(1 for r in records if r[1] == vtype and r[3] == "")
    return SLOTS[vtype] - used


def ask_type():
    while True:
        vtype = input("Vehicle type (car/bike): ").strip().lower()
        if vtype in RATES:
            return vtype
        print("Please enter car or bike.")


def ask_positive_int(message):
    while True:
        text = input(message).strip()
        if text.isdecimal() and int(text) > 0:
            return int(text)
        print("Enter a positive whole number.")


def ask_number():
    while True:
        number = input("Vehicle number: ").replace(" ", "").upper()
        if number.isalnum():
            return number
        print("Use only letters and digits.")


def vehicle_entry():
    records = load_records()
    number = ask_number()
    if any(r[0] == number and r[3] == "" for r in records):
        print("This vehicle is already parked.")
        return
    vtype = ask_type()
    if free_slots(records, vtype) <= 0:
        print("Sorry, no free slot.")
        return
    now = datetime.now().strftime(TIME_FORMAT)
    records.append([number, vtype, now, ""])
    save_records(records)
    print(f"{number} parked at {now}")


def vehicle_exit():
    records = load_records()
    number = ask_number()
    for r in records:
        if r[0] == number and r[3] == "":
            now = datetime.now()
            entry = datetime.strptime(r[2], TIME_FORMAT)
            seconds = (now - entry).total_seconds()
            hours = max(1, math.ceil(seconds / 3600))
            r[3] = now.strftime(TIME_FORMAT)
            save_records(records)
            print(f"Entry: {r[2]}   Exit: {r[3]}")
            print_bill([(r[1], hours, 1)])
            return
    print("Vehicle not found.")


def manual_bill():
    items = []
    while True:
        vtype = ask_type()
        hours = ask_positive_int("Hours parked: ")
        qty = ask_positive_int("Quantity: ")
        items.append((vtype, hours, qty))
        if input("Add another item? (y/n): ").strip().lower() != "y":
            break
    print_bill(items)


def show_slots():
    records = load_records()
    for vtype in SLOTS:
        print(f"{vtype.title()} slots free: {free_slots(records, vtype)}/{SLOTS[vtype]}")


def main():
    actions = {"1": vehicle_entry, "2": vehicle_exit,
               "3": manual_bill, "4": show_slots}
    while True:
        print("\n1. Vehicle entry\n2. Vehicle exit and bill"
              "\n3. Bill for multiple items\n4. Free slots\n5. Quit")
        choice = input("Choice: ").strip()
        if choice == "5":
            break
        if choice in actions:
            actions[choice]()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
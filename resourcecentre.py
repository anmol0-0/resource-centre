# ============================================================
# Resource Centre System
# ============================================================

MENU_MAX = 0
MENU_MIN = 5
TYPE_CAMERA = 1
TYPE_LAPTOP = 2
AVAILABLE = 'Yes'
LOANED = "No"

IDX_TAG = 0
IDX_DESC = 1
IDX_STATUS = 2
IDX_DUE = 3

cameras = [
    ["C001", "Nikon COOLPIX L32", "Yes", ""],
    ["C002", "Canon PowerShot A4000 IS", "Yes", ""],
    ["C003", "Olympus TG-6 Tough", "Yes", ""],
]

laptops = [
    ["L001", "Lenovo Yoga Pro 7", "Yes", ""],
    ["L002", "ASUS Vivobook", "Yes", ""],
    ["L003", "HP Pavilion Plus 14", "Yes", ""],
]


def count_available(items):
    return sum(1 for item in items if item[IDX_STATUS] == "Yes")


def get_valid_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def menu():
    while True:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. View available item counts")
        print("0. Quit")
        choice = get_valid_int("Enter your choice > ")
        if 0 <= choice <= 5:
            return choice
        print("Invalid choice, please enter again.\n")


def select_category():
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    item_type = get_valid_int("Enter option to select item type > ")
    if item_type == 1:
        return cameras, "Digital camera"
    elif item_type == 2:
        return laptops, "Laptop"
    print("Invalid item type.")
    return None, None


def add_item():
    print("Add an item")
    items, label = select_category()
    if items is not None:
        tag = input("Enter asset tag > ").strip()
        desc = input("Enter description > ").strip()
        items.append([tag, desc, "Yes", ""])
        print(f"{label} added.")


def display_items():
    print("Display available items")
    for item in cameras + laptops:
        if item[IDX_STATUS] == "Yes":
            print(f"{item[IDX_TAG]} - {item[IDX_DESC]}")


def loan_item():
    print("Loan an item")
    items, label = select_category()
    if items is not None:
        for item in items:
            if item[IDX_STATUS] == "Yes":
                print(f"{item[IDX_TAG]} - {item[IDX_DESC]}")
        tag = input("Enter asset tag > ").strip()
        due_date = input("Enter due date > ").strip()
        loaned = False
        for item in items:
            if item[IDX_TAG] == tag and item[IDX_STATUS] == "Yes":
                item[IDX_STATUS] = "No"
                item[IDX_DUE] = due_date
                print(f"{label} {tag} loaned out.")
                loaned = True
                break
        if not loaned:
            print("Asset tag not found or item is already loaned out.")


def return_item():
    print("Return an item")
    items, label = select_category()
    if items is not None:
        tag = input("Enter asset tag > ").strip()
        returned = False
        for item in items:
            if item[IDX_TAG] == tag and item[IDX_STATUS] == "No":
                item[IDX_STATUS] = "Yes"
                item[IDX_DUE] = ""
                print(f"{label} {tag} returned.")
                returned = True
                break
        if not returned:
            print("Asset tag not found or item was not loaned out.")


def display_counts():
    print(f"Cameras available: {count_available(cameras)}")
    print(f"Laptops available: {count_available(laptops)}")


def go():
    choice = menu()
    while choice != 0:
        if choice == 1:
            add_item()
        elif choice == 2:
            display_items()
        elif choice == 3:
            loan_item()
        elif choice == 4:
            return_item()
        elif choice == 5:
            display_counts()
        else:
            print("Invalid choice.")
        choice = menu()

    print("Good bye.")


if __name__ == "__main__":
    go()

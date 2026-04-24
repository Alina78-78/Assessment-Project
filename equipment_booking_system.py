from datetime import datetime

# Dictionary to store equipment and related bookings
equipment_data = {}

# Threshold for low-booking alert
LOW_BOOKING_THRESHOLD = 1


def add_equipment():
    """Add a new equipment item to the system."""
    equipment_name = input("Enter equipment name: ").strip()

    if not equipment_name:
        print("Error: Equipment name cannot be empty.\n")
        return

    if equipment_name in equipment_data:
        print("Error: Equipment already exists in the system.\n")
    else:
        equipment_data[equipment_name] = []
        print(f"'{equipment_name}' has been added successfully.\n")


def record_booking():
    """Record a booking for a student."""
    if not equipment_data:
        print("No equipment available. Please add equipment first.\n")
        return

    equipment_name = input("Enter equipment name to book: ").strip()

    if equipment_name not in equipment_data:
        print("Error: Equipment not found.\n")
        return

    student_name = input("Enter student name: ").strip()
    if not student_name:
        print("Error: Student name cannot be empty.\n")
        return

    booking_date = input("Enter booking date (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(booking_date, "%Y-%m-%d")
    except ValueError:
        print("Error: Invalid date format. Please use YYYY-MM-DD.\n")
        return

    # Check if equipment is already booked on the same date
    for booking in equipment_data[equipment_name]:
        if booking["date"] == booking_date:
            print("Error: This equipment is already booked on that date.\n")
            return

    booking_record = {
        "student": student_name,
        "date": booking_date
    }

    equipment_data[equipment_name].append(booking_record)
    print(f"Booking recorded for {student_name} using {equipment_name} on {booking_date}.\n")


def view_bookings():
    """Display all equipment and their booking records."""
    if not equipment_data:
        print("No equipment records found.\n")
        return

    print("\n--- Equipment Booking Records ---")
    for equipment_name, bookings in equipment_data.items():
        print(f"\nEquipment: {equipment_name}")

        if not bookings:
            print("  Status: No bookings")
        else:
            for booking in bookings:
                print(f"  Student: {booking['student']} | Date: {booking['date']}")
    print()


def search_bookings():
    """Search bookings by student name or equipment name."""
    if not equipment_data:
        print("No data available to search.\n")
        return

    search_term = input("Enter student name or equipment name: ").strip().lower()

    if not search_term:
        print("Error: Search term cannot be empty.\n")
        return

    found = False

    print("\n--- Search Results ---")

    for equipment_name, bookings in equipment_data.items():
        if search_term in equipment_name.lower():
            found = True
            print(f"\nEquipment: {equipment_name}")
            if bookings:
                for booking in bookings:
                    print(f"  Student: {booking['student']} | Date: {booking['date']}")
            else:
                print("  No bookings recorded")

        for booking in bookings:
            if search_term in booking["student"].lower():
                found = True
                print(
                    f"\nStudent: {booking['student']} | Equipment: {equipment_name} | Date: {booking['date']}"
                )

    if not found:
        print("No matching records found.")
    print()


def low_booking_alert():
    """Show equipment items with low or no bookings."""
    if not equipment_data:
        print("No equipment available.\n")
        return

    print("\n--- Low Booking Alert ---")
    low_booking_found = False

    for equipment_name, bookings in equipment_data.items():
        if len(bookings) <= LOW_BOOKING_THRESHOLD:
            low_booking_found = True
            print(f"{equipment_name} has low booking activity ({len(bookings)} booking(s)).")

    if not low_booking_found:
        print("All equipment items have healthy booking activity.")
    print()


def display_menu():
    """Display the system menu."""
    print("=== Equipment Booking System ===")
    print("1. Add new equipment")
    print("2. Record booking")
    print("3. View booking records")
    print("4. Search bookings")
    print("5. Low-booking alerts")
    print("6. Exit")


def main():
    """Main program loop."""
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_equipment()
        elif choice == "2":
            record_booking()
        elif choice == "3":
            view_bookings()
        elif choice == "4":
            search_bookings()
        elif choice == "5":
            low_booking_alert()
        elif choice == "6":
            print("Exiting system. Goodbye.")
            break
        else:
            print("Error: Invalid choice. Please select a number from 1 to 6.\n")


if __name__ == "__main__":
    main()
    
# Equipment Booking System

equipment_list = []
bookings_list = []

while True:
    print("\n----- MAIN MENU -----")
    print("1. Enter Equipment")
    print("2. Enter Student, Equipment, Date")
    print("3. View Bookings")
    print("4. Search Booking")
    print("5. End")

    choice = input("Enter your choice: ")

    if choice == "1":
        equipment_name = input("Enter equipment name: ")

        if equipment_name in equipment_list:
            print("Existing equipment")
        else:
            equipment_list.append(equipment_name)
            print("Equipment added")

    elif choice == "2":
        student_name = input("Enter student name: ")
        equipment_name = input("Enter equipment name: ")
        booking_date = input("Enter booking date: ")

        if equipment_name in equipment_list:
            available = True

            for booking in bookings_list:
                if booking["equipment"] == equipment_name and booking["date"] == booking_date:
                    available = False

            if available:
                new_booking = {
                    "student": student_name,
                    "equipment": equipment_name,
                    "date": booking_date
                }
                bookings_list.append(new_booking)
                print("Booking recorded")
            else:
                print("Equipment not available")
        else:
            print("Equipment does not exist")

    elif choice == "3":
        if len(bookings_list) == 0:
            print("No bookings available")
        else:
            print("\n--- Bookings List ---")
            for booking in bookings_list:
                print("Student:", booking["student"])
                print("Equipment:", booking["equipment"])
                print("Date:", booking["date"])
                print("----------------------")

    elif choice == "4":
        search_term = input("Enter search term: ")
        found = False

        for booking in bookings_list:
            if booking["student"] == search_term or booking["equipment"] == search_term:
                print("\nMatching Booking")
                print("Student:", booking["student"])
                print("Equipment:", booking["equipment"])
                print("Date:", booking["date"])
                print("----------------------")
                found = True

        if not found:
            print("No matching booking found")

    elif choice == "5":
        print("Program ended")
        break

    else:
        print("Invalid option")
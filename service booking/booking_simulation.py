service_slots = {
    "Service Center A": ["10:00 AM", "2:00 PM"],
    "Service Center B": ["11:00 AM", "4:00 PM"],
}

def book_service():
    print("Available Service Slots:\n")

    for center, slots in service_slots.items():
        print(center)
        for slot in slots:
            print(f"  - {slot}")
        print()

    selected_center = "Service Center A"
    selected_slot = "10:00 AM"

    print("✅ Booking Confirmed")
    print(f"Service Center: {selected_center}")
    print(f"Time Slot: {selected_slot}")
    print("Booking ID: SV12345")

if __name__ == "__main__":
    book_service()

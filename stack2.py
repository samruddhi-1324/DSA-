

class RailwayReservation:

    def __init__(self):
        self.stack = []

    # 1. Book Ticket (PUSH)
    def book_ticket(self):
        ticket_id = int(input("Enter Ticket ID: "))
        self.stack.append(ticket_id)
        print("Ticket booked successfully!")

    # 2. Display Booked Tickets
    def display_tickets(self):
        if len(self.stack) == 0:
            print("No tickets booked.")
        else:
            print("Booked Ticket IDs:")
            for ticket in reversed(self.stack):
                print(ticket)

    # 3. Cancel Last Booked Ticket (POP)
    def cancel_ticket(self):
        if len(self.stack) == 0:
            print("No tickets available to cancel.")
        else:
            cancelled = self.stack.pop()
            print("Cancelled Ticket ID:", cancelled)

    # 4. Search Ticket
    def search_ticket(self):
        ticket_id = int(input("Enter Ticket ID to search: "))

        if ticket_id in self.stack:
            print("Ticket found!")
        else:
            print("Ticket not found.")

    # 5. Total Booked Tickets
    def total_tickets(self):
        print("Total Booked Tickets:", len(self.stack))


# Main Program
obj = RailwayReservation()

while True:

    print("\n===== RAILWAY RESERVATION SYSTEM =====")
    print("1. Book Ticket")
    print("2. Display Booked Tickets")
    print("3. Cancel Last Booked Ticket")
    print("4. Search Ticket")
    print("5. Total Booked Tickets")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        obj.book_ticket()

    elif choice == 2:
        obj.display_tickets()

    elif choice == 3:
        obj.cancel_ticket()

    elif choice == 4:
        obj.search_ticket()

    elif choice == 5:
        obj.total_tickets()

    elif choice == 6:
        print("Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")

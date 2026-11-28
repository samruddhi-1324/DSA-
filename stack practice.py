
class RailwayStack:

    def __init__(self):
        self.stack = []

    # 1. PUSH - Book a ticket
    def book_ticket(self, ticket_id):
        self.stack.append(ticket_id)
        print("Ticket booked successfully!")

    # 2. DISPLAY - Show all booked tickets
    def display_tickets(self):
        if len(self.stack) == 0:
            print("No booked tickets!")
        else:
            print("Booked Tickets (Top to Bottom):")
            for ticket in reversed(self.stack):
                print(ticket)

    # 3. POP - Cancel latest ticket
    # 4. Display cancelled ticket ID
    def cancel_ticket(self):
        if len(self.stack) == 0:
            print("No tickets to cancel!")
        else:
            cancelled = self.stack.pop()
            print("Cancelled Ticket ID:", cancelled)

    # 5. SEARCH - Search ticket ID
    def search_ticket(self, ticket_id):
        if ticket_id in self.stack:
            print("Ticket Found!")
        else:
            print("Ticket Not Found!")

    # 6. COUNT - Total booked tickets
    def total_tickets(self):
        print("Total Booked Tickets:", len(self.stack))


# MAIN PROGRAM

r = RailwayStack()

while True:

    print("\n--- RAILWAY RESERVATION SYSTEM ---")
    print("1. Book Ticket")
    print("2. Display All Tickets")
    print("3. Cancel Latest Ticket")
    print("4. Search Ticket")
    print("5. Total Booked Tickets")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        ticket_id = int(input("Enter Ticket ID: "))
        r.book_ticket(ticket_id)

    elif choice == 2:
        r.display_tickets()

    elif choice == 3:
        r.cancel_ticket()

    elif choice == 4:
        ticket_id = int(input("Enter Ticket ID to Search: "))
        r.search_ticket(ticket_id)

    elif choice == 5:
        r.total_tickets()

    elif choice == 6:
        print("Program Ended!")
        break

    else:
        print("Invalid Choice!")

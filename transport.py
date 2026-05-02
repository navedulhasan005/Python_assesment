import random
import string

class BusReservation:
    def __init__(self):
        # Predefined routes with fixed prices
        self.routes = {
            1: {"path": "Mumbai to Pune", "price": 500},
            2: {"path": "Delhi to Jaipur", "price": 600},
            3: {"path": "Bangalore to Chennai", "price": 750},
            4: {"path": "Hyderabad to Vijayawada", "price": 450}
        }
        # Tracks assigned seats and bookings: {route_id: [list_of_occupied_seats]}
        self.route_occupancy = {route: [] for route in self.routes}
        self.tickets = {}  # Stores ticket data by Ticket ID
        self.max_seats = 40

    def show_routes(self):
        print("\n--- Available Routes ---")
        for r_id, info in self.routes.items():
            print(f"{r_id}. {info['path']} - ₹{info['price']}")

    def book_ticket(self, name, age, mobile, route_id):
        # Validate route
        if route_id not in self.routes:
            return "Error: Invalid Route Selection."
        
        # Check seat availability
        occupied_seats = self.route_occupancy[route_id]
        if len(occupied_seats) >= self.max_seats:
            return "Error: Bus is full for this route."

        # Assign next available seat
        seat_no = len(occupied_seats) + 1
        occupied_seats.append(seat_no)

        # Generate Unique Ticket ID (e.g., BUS1234)
        ticket_id = "TIX" + "".join(random.choices(string.digits, k=4))
        
        self.tickets[ticket_id] = {
            "Passenger": name,
            "Age": age,
            "Mobile": mobile,
            "Route": self.routes[route_id]["path"],
            "Seat": seat_no,
            "Fare": self.routes[route_id]["price"]
        }
        
        return f"Success! Ticket ID: {ticket_id} | Seat: {seat_no}"

    def view_ticket(self, ticket_id):
        ticket = self.tickets.get(ticket_id)
        if ticket:
            print(f"\n--- Ticket Details: {ticket_id} ---")
            for key, value in ticket.items():
                print(f"{key}: {value}")
        else:
            print("Error: Ticket ID not found.")

    def cancel_ticket(self, ticket_id):
        if ticket_id in self.tickets:
            # Note: In a real system, we'd free the specific seat number.
            # Here, we remove the record and adjust occupancy count.
            ticket_info = self.tickets.pop(ticket_id)
            # Find the route to free up the seat count
            for r_id, info in self.routes.items():
                if info["path"] == ticket_info["Route"]:
                    self.route_occupancy[r_id].remove(ticket_info["Seat"])
                    break
            return f"Success: Ticket {ticket_id} has been cancelled."
        return "Error: Ticket ID not found."

# --- Interaction Logic ---
def main():
    bus_system = BusReservation()
    
    while True:
        print("\n--- Bus Reservation System ---")
        print("1. Show Routes\n2. Book Ticket\n3. View Ticket\n4. Cancel Ticket\n5. Exit")
        choice = input("Select an option: ")

        if choice == '1':
            bus_system.show_routes()

        elif choice == '2':
            bus_system.show_routes()
            try:
                r_id = int(input("Enter Route Number: "))
                name = input("Passenger Name: ")
                age = int(input("Passenger Age: "))
                mobile = input("Mobile Number: ")
                print(bus_system.book_ticket(name, age, mobile, r_id))
            except ValueError:
                print("Invalid input. Please enter numbers for age and route.")

        elif choice == '3':
            tid = input("Enter Ticket ID: ").upper()
            bus_system.view_ticket(tid)

        elif choice == '4':
            tid = input("Enter Ticket ID to cancel: ").upper()
            print(bus_system.cancel_ticket(tid))

        elif choice == '5':
            print("Thank you for using our service!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
import json
import datetime

class Ticket:
    def __init__(self, id, description, priority, status="open", assigned_to=None, created_at=None, updated_at=None):
        self.id = id
        self.description = description
        self.priority = priority
        self.status = status
        self.assigned_to = assigned_to
        self.created_at = created_at if created_at else datetime.datetime.now()
        self.updated_at = updated_at if updated_at else self.created_at

    def update_status(self, status):
        self.status = status
        self.updated_at = datetime.datetime.now()

    def assign(self, user):
        self.assigned_to = user
        self.updated_at = datetime.datetime.now()

    def to_dict(self):
        return {
            "id": self.id,
            "description": self.description,
            "priority": self.priority,
            "status": self.status,
            "assigned_to": self.assigned_to,
            "created_at": str(self.created_at),
            "updated_at": str(self.updated_at)
        }

class TicketingSystem:
    def __init__(self, storage_file="tickets.json"):
        self.tickets = []
        self.next_id = 1
        self.storage_file = storage_file
        self.load_tickets()

    def load_tickets(self):
        try:
            with open(self.storage_file, "r") as f:
                data = json.load(f)
                self.tickets = [Ticket(**ticket) for ticket in data]
                self.next_id = max(ticket.id for ticket in self.tickets) + 1 if self.tickets else 1
        except FileNotFoundError:
            pass

    def save_tickets(self):
        with open(self.storage_file, "w") as f:
            json.dump([ticket.to_dict() for ticket in self.tickets], f, indent=4)

    def create_ticket(self, description, priority, assigned_to=None):
        ticket = Ticket(self.next_id, description, priority, assigned_to=assigned_to)
        self.tickets.append(ticket)
        self.next_id += 1
        self.save_tickets()
        return ticket

    def get_ticket(self, id):
        return next((t for t in self.tickets if t.id == id), None)

    def update_ticket(self, id, status=None, assigned_to=None):
        ticket = self.get_ticket(id)
        if ticket:
            if status:
                ticket.update_status(status)
            if assigned_to:
                ticket.assign(assigned_to)
            self.save_tickets()
            return True
        return False

    def list_tickets(self, status=None):
        return [t for t in self.tickets if not status or t.status == status]

# Example usage with basic CLI
if __name__ == "__main__":
    system = TicketingSystem()
    # Create tickets
    ticket1 = system.create_ticket("Server down", "high", "Aaron Van Auken")
    ticket2 = system.create_ticket("Printer issue", "low")
    # Update ticket
    system.update_ticket(ticket1.id, status="in_progress")
    # List open tickets
    print("Open Tickets:", [t.to_dict() for t in system.list_tickets("open")])
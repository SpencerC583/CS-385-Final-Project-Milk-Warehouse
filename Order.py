from datetime import datetime
from itertools import count

STATUSES = ["Pending", "Packing", "Out for Delivery", "Delivered"]


class Order:
    _counter = count(1)

    def __init__(self, destination, delivery_date):
        self.order_id = f"ORD-{next(Order._counter):04d}"
        self.destination = destination
        self.delivery_date = delivery_date
        self.status = "Pending"
        self.items = []
        #^Milk n shit in here^
        
        self.delivered_at = None

    def add_item(self, milk, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if quantity > milk.volume:
            raise ValueError(f"Batch {milk.batch_id} only has "
                             f"{milk.volume} gal.")
        self.items.append((milk, quantity))

    def advance(self):
        """Move to the next status: Pending > Packing > Out for Delivery > Delivered."""
        index = STATUSES.index(self.status)
        if index == len(STATUSES) - 1:
            raise ValueError("Order is already delivered.")
        self.status = STATUSES[index + 1]
        if self.status == "Delivered":
            self.delivered_at = datetime.now()

    def packing_slip(self):
        lines = [f"PACKING SLIP - {self.order_id}",
                 f"Destination: {self.destination}",
                 f"Delivery date: {self.delivery_date:%Y-%m-%d}",
                 f"Status: {self.status}"]
        if self.delivered_at:
            lines.append(f"Delivered: {self.delivered_at:%Y-%m-%d %H:%M}")
        lines.append("Items:")
        for milk, quantity in self.items:
            lines.append(f"  {milk.product_type} - {quantity} gal "
                         f"(Batch {milk.batch_id})")
        return "\n".join(lines)
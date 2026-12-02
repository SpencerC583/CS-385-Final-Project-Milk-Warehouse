from datetime import datetime, timedelta

from Milk import Milk
from Order import Order

# Print info about some milk batches
milk1 = Milk("Giuseppe Farms", 50, 36, True, "whole")
milk2 = Milk("Spencer's Dairyland", 30, 45, True, "skim")
milk3 = Milk("fuck you", 30, 45, True, "cream", date=datetime(2001, 9, 11, 8, 46, 0))

print("MILK")
for milk in (milk1, milk2, milk3):
    print(milk)
    for warning in milk.warnings():
        print("  WARNING:", warning)

# print info about an ordef
order = Order("big ol milk man who wants A LOT of milk", datetime.now() + timedelta(days=1))
order.add_item(milk1, 20)
order.add_item(milk2, 10)
order.add_item(milk3, 1)

print("\nORDER")
print(order.packing_slip())

order.advance()

print("\nORDER, now packing")
print(order.packing_slip())

order.advance()

print("\nORDER, now out for del")
print(order.packing_slip())

order.advance()

print("\nORDER, now delivered")
print(order.packing_slip())
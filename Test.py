from datetime import datetime, timedelta

from Milk import Milk
from Order import Order

# Print info about some milk batches
milk1 = Milk("Giuseppe Farms", 50, 36, True, "whole")
milk2 = Milk("Spencer's Dairyland", 30, 45, True, "skim")

print("MILK")
for milk in (milk1, milk2):
    print(milk)
    for warning in milk.warnings():
        print("  WARNING:", warning)

# print info about an ordef
order = Order("big ol milk man who wants A LOT of milk", datetime.now() + timedelta(days=1))
order.add_item(milk1, 20)
order.add_item(milk2, 10)

print("\nORDER")
print(order.packing_slip())
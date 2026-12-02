from Milk import Milk
from datetime import timedelta 

class Milk_Shelf:
    shelf = [Milk]
    def __init__(self, milk_bundle=[Milk]):
        self.shelf = milk_bundle

    def check_shelf_temp(self):
        for milk in self.shelf:
            if isinstance(milk, Milk):
                if milk.temperature_ok():
                    print("Pass")
                else:
                    print("Warning: Temperature outside safe zone")

milk1 = Milk("Giuseppe Farms", 50, 36, True, "whole")
milk2 = Milk("Spencer's Dairyland", 30, 60, True, "skim")
milk_array = [milk1, milk2]
shelf1 = Milk_Shelf(milk_array)
shelf1.check_shelf_temp()
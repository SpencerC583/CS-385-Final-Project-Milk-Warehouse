from Milk import Milk
from datetime import timedelta 

class Milk_Shelf:
    shelf = [Milk]
    def __init__(self, milk_bundle=[Milk]):
        self.shelf = milk_bundle

    def upload_data(self, milk:Milk, passed_temp=True):
        if(passed_temp):
            print("Batch: " + milk.batch_id + " passed temperature check.")
            #ooohhhhhh im taking this batches data and putting it in a data base
        else:
            print("Batch: " + milk.batch_id + " failed temperature check. Sending alert.")
            #ooooohhhhh yeah, this is goin in the data base logs

    def check_shelf_temp(self):
        for milk in self.shelf:
            if isinstance(milk, Milk):
                if milk.temperature_ok():
                    self.upload_data(milk, True)
                else:
                    self.upload_data(milk, False)

milk1 = Milk("Giuseppe Farms", 50, 36, True, "whole")
milk2 = Milk("Spencer's Dairyland", 30, 60, True, "skim")
milk_array = [milk1, milk2]
shelf1 = Milk_Shelf(milk_array)
shelf1.check_shelf_temp()
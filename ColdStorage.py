from Milk import Milk
from datetime import timedelta 
import threading

class Milk_Shelf:
    shelf = [Milk]
    number_of_alerts = 0
    alert_went_off = False
    def __init__(self, milk_bundle=[Milk]):
        self.shelf = milk_bundle
        self.number_of_alerts = 0
        self.alert_went_off = False

    def upload_data(self, milk:Milk, passed_temp=True):
        if(passed_temp):
            print("Batch: " + milk.batch_id + " passed temperature check.")
            #ooohhhhhh im taking this batches data and putting it in a data base
        else:
            print("Batch: " + milk.batch_id + " failed temperature check. Sending alert.")
            #ooooohhhhh yeah, this is goin in the data base logs
    
    def raise_alert(self):
        #ping the terminal that can view the milk shelves
        print("Yup yup yup, it's official. This shelf is code rotted.")

    def check_shelf_temp(self):
        for milk in self.shelf:
            if isinstance(milk, Milk):
                if milk.temperature_ok():
                    self.upload_data(milk, True)
                else:
                    self.upload_data(milk, False)
                    if not self.alert_went_off:
                        self.alert_went_off = True
        if(self.alert_went_off):
            self.number_of_alerts += 1
        else:
            self.number_of_alerts = 0
        if (self.number_of_alerts == 3):
            self.raise_alert()

if __name__ == "__main__":
    milk1 = Milk("Giuseppe Farms", 50, 36, True, "whole")
    milk2 = Milk("Spencer's Dairyland", 30, 60, True, "skim")
    milk3 = Milk("Spencer's Dairyland", 30, 36, True, "skim")
    milk4 = Milk("Spencer's Dairyland", 30, 60, True, "skim")
    milk_array = [milk1, milk2, milk3, milk4]
    shelf1 = Milk_Shelf(milk_array)
    shelf1.check_shelf_temp()
    shelf1.check_shelf_temp()
    shelf1.check_shelf_temp()
    print(shelf1.number_of_alerts)
    #Handling the checks every 5 minutes
    #threading.Event().wait(300)    This waits for 5 minutes
    #shelf1.check_shelf_temp()     do this for each shelf then loop these last 2 lines
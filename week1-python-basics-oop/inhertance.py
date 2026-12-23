
class vehicle:
    def __init__(self, driver_name, number_plate):
        self.driver_name = driver_name
        self.number_plate = number_plate
    def start_ride(self):
        print(f"{self.driver_name} started the ride ({self.number_plate})")

class ola_bike(vehicle):
    def __init__(self, driver_name, number_plate, helmet_available):
        super().__init__(driver_name, number_plate)
        self.helmet_available = helmet_available
    def check_helmet(self):
        if self.helmet_available is True:
            print("Extra Helmet is ready for rider")
        else:
            print("No extra helmet avaliable")


ashok_bike = ola_bike("Ashok", "TN-69-AB-8768", True)
anitha_bike = ola_bike("Anitha", "TN-71-AB-6857", False)
athvika_bike = ola_bike("Athvika", "TN-01-AB-6798", True)
kaje_bike = ola_bike("Kaje", "TN-29-AB-3465", False)

anitha_bike.start_ride()
kaje_bike.start_ride()


anitha_bike.check_helmet()
ashok_bike.check_helmet()


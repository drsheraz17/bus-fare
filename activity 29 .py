# Parent class
class Vehicle:
    def __init__(self, capacity):
        self.capacity = capacity

    def fare(self):
        return self.capacity * 100


# Child class
class Bus(Vehicle):
    def fare(self):
        # get fare from parent class (Vehicle)
        total_fare = super().fare()
        # add 10% maintenance charge
        maintenance_charge = total_fare * 0.10
        return total_fare + maintenance_charge


# Example usage
bus = Bus(50)  # Bus with 50 seats
print("Total Bus Fare:", bus.fare())

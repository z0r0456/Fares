class Vehicle:
    def __init__(self, capacity):
        """
        Initialize a vehicle with a given capacity.
        """
        self.capacity = capacity

class Bus(Vehicle):
    def __init__(self, capacity, fare_per_passenger):
        """
        Initialize a bus with capacity and fare per passenger.
        """
        super().__init__(capacity)
        self.fare_per_passenger = fare_per_passenger

    def total_fare(self, passengers):
        """
        Calculate the total fare for the given number of passengers.
        Raise an error if passengers exceed capacity.
        """
        if passengers > self.capacity:
            raise ValueError("Number of passengers exceeds bus capacity.")
        return passengers * self.fare_per_passenger

# Example usage
try:
    bus = Bus(50, 20)  # Bus with capacity 50 and fare per passenger 20
    print("Total Fare:", bus.total_fare(45))  # Should print 900
    print("Total Fare:", bus.total_fare(55))  # Should raise ValueError
except ValueError as e:
    print(e)


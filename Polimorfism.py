class Bus:

    def calculate_fare(self, distance):
        return distance * 1


class Taxi:

    def calculate_fare(self, distance):
        return distance * 3


class Metro:

    def calculate_fare(self, distance):
        return distance * 1.5


class Train:

    def calculate_fare(self, distance):
        return distance * 2


class ElectricScooter:

    def calculate_fare(self, distance):
        return distance * 0.8


class AirTaxi:

    def calculate_fare(self, distance):
        return distance * 10


distance = 10

bus = Bus()
taxi = Taxi()
metro = Metro()
train = Train()
scooter = ElectricScooter()
airtaxi = AirTaxi()

print("Bus:", bus.calculate_fare(distance))
print("Taxi:", taxi.calculate_fare(distance))
print("Metro:", metro.calculate_fare(distance))
print("Train:", train.calculate_fare(distance))
print("Scooter:", scooter.calculate_fare(distance))
print("AirTaxi:", airtaxi.calculate_fare(distance))
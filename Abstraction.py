from abc import ABC, abstractmethod

class SmartService(ABC):

    @abstractmethod
    def activate_service(self):
        pass

    @abstractmethod
    def generate_report(self):
        pass

    @abstractmethod
    def calculate_cost(self):
        pass


class EmergencyService(ABC):

    @abstractmethod
    def activate_service(self):
        pass

    @abstractmethod
    def generate_report(self):
        pass

    @abstractmethod
    def calculate_cost(self):
        pass


class WaterService(SmartService):

    def activate_service(self):
        print("Water Service Activated")

    def generate_report(self):
        print("Water Consumption Report Generated")

    def calculate_cost(self):
        return 100


class Ambulance(EmergencyService):

    def __init__(self):

        self.timer = 15
        self.resources = 3
        self.priority = "HIGH"

    def activate_service(self):
        print("Ambulance Activated")

    def generate_report(self):
        print("Priority:", self.priority)
        print("Resources Available:", self.resources)
        print("Response Time:", self.timer, "minutes")

    def calculate_cost(self):
        return 500


water = WaterService()

water.activate_service()
water.generate_report()
print("Cost:", water.calculate_cost())

print()

ambulance = Ambulance()

ambulance.activate_service()
ambulance.generate_report()
print("Cost:", ambulance.calculate_cost())
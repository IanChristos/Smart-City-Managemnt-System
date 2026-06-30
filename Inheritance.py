class Citizen:

    def __init__(self, name, age, citizen_id):
        self.name = name
        self.age = age
        self.__citizen_id = citizen_id

    def show_id(self):
        return self.__citizen_id

    def calculate_city_benefits(self):
        return 0


class StudentCitizen(Citizen):

    def __init__(self, name, age, citizen_id, university):
        super().__init__(name, age, citizen_id)
        self.university = university

    def calculate_city_benefits(self):
        return 150


class WorkingCitizen(Citizen):

    def __init__(self, name, age, citizen_id, company):
        super().__init__(name, age, citizen_id)
        self.company = company

    def calculate_city_benefits(self):
        return 100


class SeniorCitizen(Citizen):

    def __init__(self, name, age, citizen_id):
        super().__init__(name, age, citizen_id)

    def calculate_city_benefits(self):
        return 300


class TouristCitizen(Citizen):

    def __init__(self, name, age, citizen_id, country):
        super().__init__(name, age, citizen_id)
        self.country = country

    def calculate_city_benefits(self):
        return 50


student1 = StudentCitizen("Ian",21,83220,"Dorset")

worker1 = WorkingCitizen("John",35,1001,"Google")

senior1 = SeniorCitizen("Mary",70,2001)

tourist1 = TouristCitizen("Alex",25,3001,"Brazil")

print(student1.calculate_city_benefits())
print(worker1.calculate_city_benefits())
print(senior1.calculate_city_benefits())
print(tourist1.calculate_city_benefits())
class CityEmployee:

    def __init__(self, employee_id, name, salary):

        self.__employee_id = employee_id
        self.__name = name
        self.__salary = salary
#getting the encapsulated methods
    def get_employee_id(self):
        return self.__employee_id

    def get_name(self):
        return self.__name

    def get_salary(self):
        return self.__salary

#setting with validation
    def set_salary(self, salary):

        if salary > 0:
            self.__salary = salary

        else:
            print("Invalid Salary")

#calculating the bonus
    def calculate_bonus(self):
        return self.__salary * 0.10


class TransportStaff(CityEmployee):

    def calculate_bonus(self):
        return self.get_salary() * 0.15


class HealthcareStaff(CityEmployee):

    def calculate_bonus(self):
        return self.get_salary() * 0.20


class ITStaff(CityEmployee):

    def calculate_bonus(self):
        return self.get_salary() * 0.25


transport1 = TransportStaff(101,"John",3000)
healthcare1 = HealthcareStaff(102,"Mary",4000)
it1 = ITStaff(103,"Ian",5000)

print(transport1.calculate_bonus())
print(healthcare1.calculate_bonus())
print(it1.calculate_bonus())
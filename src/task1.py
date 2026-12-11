import csv


# Custom exception for negative salaries
class InvalidSalaryError(Exception):
    pass


# *extras collects extra amounts, **options collects named settings like cap
def bonus(salary, rate=0.1, *extras, **options):
    total = salary * rate + sum(extras)
    if "cap" in options:
        total = min(total, options["cap"])
    return total


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"{self.name} - monthly salary {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)  # reuse the parent's setup and check
        self.team_size = team_size

    def get_details(self):  # overrides the parent method
        return f"{super().get_details()}, team size {self.team_size}"


# Read the data (run this script from the project folder)
with open("data/employees.csv", newline="") as file:
    employees = list(csv.DictReader(file))
for e in employees:
    e["salary"] = int(e["salary"])  # CSV values are text

# List comprehension
above_50000 = [e["name"] for e in employees if e["salary"] > 50000]
print("Above 50000:", above_50000)

# filter + lambda
chennai = list(filter(lambda e: e["city"] == "Chennai", employees))
print("Chennai:", [e["name"] for e in chennai])

# map + lambda: 10% raise
raised = list(map(lambda e: round(e["salary"] * 1.10), employees))
print("After 10% raise:", raised)

# Exception handling
try:
    Employee("Test", -500)
except InvalidSalaryError as error:
    print("Error:", error)
finally:
    print("Transaction finished")

# Functions and classes
print("Bonus:", bonus(30000))
print("Bonus with extras:", bonus(60000, 0.2, 1000, 500))
print("Bonus with cap:", bonus(90000, 0.2, 5000, cap=15000))

emp = Employee("Priya", 45000)
print(emp.get_details(), "| annual:", emp.annual_salary())
print(Manager("Divya", 75000, 5).get_details())

# continue and break (a dummy 0 salary is added to show continue)
for e in [{"name": "Dummy", "salary": 0}] + employees:
    if e["salary"] == 0:
        continue
    print("Processed:", e["name"], e["salary"])
    if e["salary"] > 85000:
        break
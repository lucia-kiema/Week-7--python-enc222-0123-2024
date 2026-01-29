class Employee:
    # Parameterized constructor
    def __init__(self, name, age, service_year, salary):
        self.name = name
        self.age = age
        self.service_year = service_year
        self.salary = salary

    # Destructor
    def __del__(self):
        pass

    # Accessor member functions
    def getName(self):
        return self.name

    def getAge(self):
        return self.age

    def getServiceYear(self):
        return self.service_year

    def getSalary(self):
        return self.salary



emp = Employee("Lucia", 23, 3, 75000)

print("Name:", emp.getName())
print("Age:", emp.getAge())
print("Service Year:", emp.getServiceYear())
print("Salary:", emp.getSalary())

#mini project for employee salary

class Employee:
    
    
    def __init__(self, name, basic_salary):
        self.name = name
        self.basic_salary = basic_salary
    
    
    def calculate_yearly_salary(self):
        return self.basic_salary * 12
    
    
    def give_bonus(self, bonus_amount):
        self.basic_salary += bonus_amount
        print("Bonus added successfully!")
    
    
    def display_details(self):
        print("\nEmployee Details")
        print("Name:", self.name)
        print("Monthly Salary:", self.basic_salary)
        print("Yearly Salary:", self.calculate_yearly_salary())

name = input("Enter employee name: ")
salary = float(input("Enter monthly salary: "))


emp1 = Employee(name, salary)


emp1.display_details()


bonus = float(input("\nEnter bonus amount: "))
emp1.give_bonus(bonus)


emp1.display_details()

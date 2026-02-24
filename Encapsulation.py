# Encapsulation means hiding internal details of a class and only exposing what’s necessary. It helps to protect important data from being changed directly and keeps the code secure and organized.

class Employee:
    def __init__(self, name, salary, age):
        self.name = name # public attribute
        self.__salary = salary # private attribute
        self._age = age        # protected attribute
    
    # getter and setter methods are used to access and modify private attributes safely.
    def get_salary(self):
        return self.__salary
    def set_salary(self, new_salary):
        self.__salary = new_salary

class Department(Employee):
    def __init__(self, name, salary, age):
        super().__init__(name, salary, age)

employee1 = Employee("karan", 234567, 28)
print(employee1.name)
# print(employee1.__salary) # This will give error

print(employee1.get_salary()) # Access salary using getter

employee1.set_salary(6000000) # Update salary using setter

print(employee1.get_salary())

print(employee1._age)

class BankAccount:
    def __init__(self):
        self.balance = 1000

    def _show_balance(self):
        print(f"Balance: ₹{self.balance}")  # Protected method

    def __update_balance(self, amount):
        self.balance += amount             # Private method

    def deposit(self, amount):
        if amount > 0:
            self.__update_balance(amount)  # Accessing private method internally
            self._show_balance()           # Accessing protected method
        else:
            print("Invalid deposit amount!")
            
account = BankAccount()
account._show_balance()      # Works, but should be treated as internal
# account.__update_balance(500)  # Error: private method
account.deposit(500)         # Uses both methods internally
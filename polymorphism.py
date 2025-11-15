class Calculator:
    def calc(self):
        pass  

class Addition(Calculator):
    def calc(self):
        x = int(input("Enter 1st number for Addition: "))
        y = int(input("Enter 2nd number for Addition: "))
        return f"Addition: {x + y}"

class Subtraction(Calculator):
    def calc(self):
        x = int(input("Enter 1st number for Subtraction: "))
        y = int(input("Enter 2nd number for Subtraction: "))
        return f"Subtraction: {x - y}"

operations = [Addition(), Subtraction()]

for operation in operations:
    print(operation.calc())

print("hello")


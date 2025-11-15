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

add_obj = Addition()
sub_obj = Subtraction()

print("Choose an operation:")
print("1. Addition")
print("2. Subtraction")

choice = int(input("Enter your choice: "))

if choice == 1:
    print(add_obj.calc())
elif choice == 2:
    print(sub_obj.calc())
else:
    print("Invalid choice!")

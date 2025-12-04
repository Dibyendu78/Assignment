

employees = {}

n = int(input("Enter number of employees: "))

for _ in range(n):
    name = input("Enter employee name: ")
    salary = float(input(f"Enter salary of {name}: "))
    employees[name] = salary

# List comprehension to calculate updated salaries    
updated = [(name, sal, sal * 1.10) for name, sal in employees.items()]

print("\n--- Salary Update (10% Hike) ---")
for name, old, new in updated:
    print(f"{name}: Current = ₹{old}, Updated = ₹{new:.2f}")

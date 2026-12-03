def calculate_premium(name, age, coverage_amount):
    base_rate = 0.05  # Base rate for premium calculation
    age_factor = 1 + (age - 30) * 0.01  # Increase rate by 1% for each year above 30
    premium = coverage_amount * base_rate * age_factor
    return premium

name = input("Enter your name: ")
age = int(input("Enter your age: "))
coverage_amount = float(input("Enter desired coverage amount: "))

result = calculate_premium(name, age, coverage_amount)
print(f"Hey {name}, your Calculated Premium is: {result:}")

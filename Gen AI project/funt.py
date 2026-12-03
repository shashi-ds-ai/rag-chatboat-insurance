# def calculate_premium(name, age, coverage_amount):
#     base_rate = 0.05  # Base rate for premium calculation
#     age_factor = 1 + (age - 30) * 0.01  # Increase rate by 1% for each year above 30
#     premium = coverage_amount * base_rate * age_factor
#     return premium

# name = input("Enter your name: ")
# age = int(input("Enter your age: "))
# coverage_amount = float(input("Enter desired coverage amount: "))

# result = calculate_premium(name, age, coverage_amount)
# print(f"Hey {name}, your Calculated Premium is: {result:}")
import os
from dotenv import load_dotenv
from groq import Groq

# Load GROQ_API_KEY from your .env file
load_dotenv()
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def calculate_premium(name, age, coverage_amount):
    base_rate = 0.05  # Base rate for premium calculation
    age_factor = 1 + (age - 30) * 0.01  # Increase rate by 1% for each year above 30
    premium = coverage_amount * base_rate * age_factor
    return premium

# 1. Take input from the end user in the Terminal
name = input("Enter your name: ")
age = int(input("Enter your age: "))
coverage_amount = float(input("Enter desired coverage amount (in INR): "))

# 2. Calculate and print the exact premium
result = calculate_premium(name, age, coverage_amount)
print(f"\nHey {name}, your Calculated Premium is: ₹{result:.2f}\n")

# 3. Send the result to Groq AI for a personalized explanation
prompt = f"""
You are a friendly insurance advisor. 
Write a short summary for {name} (age {age}) who wants ₹{coverage_amount:,.2f} in coverage.
Their calculated annual premium is ₹{result:,.2f} (based on a 5% base rate adjusted by 1% per year from age 30).
Briefly explain how their age affected the rate and give one helpful tip.
"""

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[{"role": "user", "content": prompt}]
)

print("AI Advisor Summary:")
print(response.choices[0].message.content)



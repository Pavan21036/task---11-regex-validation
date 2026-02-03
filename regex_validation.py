
import re

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_mobile(mobile):
    pattern = r'^[6-9]\d{9}$'
    return re.match(pattern, mobile) is not None

def validate_password(password):
    pattern = r'^(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$'
    return re.match(pattern, password) is not None

email = input("Enter email: ")
mobile = input("Enter mobile number: ")
password = input("Enter password: ")

print("\nValidation Results:")

print("Email:", "Valid" if validate_email(email) else "Invalid")
print("Mobile:", "Valid" if validate_mobile(mobile) else "Invalid")
print("Password:", "Strong" if validate_password(password) else "Weak")


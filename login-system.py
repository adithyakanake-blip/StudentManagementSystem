raw_email =input("Enter your email: ")
raw_password = input("Enter your password: ")

email = raw_email.lower().strip()
password = raw_password.strip()

if not email or not password:
    print("Email and password cannot be empty.")
elif "@" not in email or "." not in email:
    print("Invalid email format.")
elif len(password) < 6:
    print("Password must be at least 6 characters long.")
else:
    print(f"Login successful for {email}.")
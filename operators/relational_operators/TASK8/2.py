username = "admin"
password = "12345678"

u_name = input("Enter username: ")
u_password = input("Enter password: ")

if username == u_name and password == u_password:
    print("Login successful")
else:
    print("Invalid credentials")

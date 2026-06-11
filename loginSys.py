usernames = {
    "admin": "admin123",
    "customer": "customer123",
    "cashier": "cashier123"
}
roles = {
    "admin": "admin",
    "customer": "customer",
    "cashier": "cashier"
}
def login():
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    
    if username in usernames and usernames[username] == password:
        print(f"Login successful! Welcome {username}.")
        return roles[username]
    else:
        print("Invalid username or password. Please try again.")
        return None
def admin_actions():
    print("Admin actions: ")
    print("1. Manage users")
    print("2. View reports")
    print("3. Manage inventory")
def customer_actions():
    print("Customer actions: ")
    print("1. Browse products")
    print("2. Make a purchase")
def cashier_actions():
    print("Cashier actions: ")
    print("1. Process transactions")
    print("2. Manage inventory")
def main():
    role = login()
    if role == "admin":
        admin_actions()
    elif role == "customer":
        customer_actions()
    elif role == "cashier":
        cashier_actions()
if __name__ == "__main__":    main()


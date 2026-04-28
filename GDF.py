# file_size = 5
# file_type = "exe"

# if file_size == 0:
#     print("No file Uploaded")
# elif file_size > 5: 
#         print("file too large")
# elif file_size not in ("jpg", "png", "pdf"):
#         print("invalid file type")
# elif file_type == "exe":
#         print("file is and executable and not allowed")
# else:
#             print("file uploaded")
    

#     # write a basic payment processing sysytem 
#     # write a python program that ask the user the amount he wants to withdraw
#     #conditions
#     #if the amont is less than or equal to the balance print payment sucessfu
#     #if amount is gretaer than the balence print insufficent funds
#     #if the amout is less than equal to 0 print invalid account balance 
#     #if there no network print service temporary unavaliable 


# # System Setup
# balance = 50000 
# has_network = False # Change to False to test network error

# print("--- PAYMENT SYSTEM ---")
# Amount = float(input("Enter amount to withdraw: "))

# # Logic Check
# if not has_network:
#     print("service temporary unavailable")

# elif Amount <= 0:
#     print("invalid account balance")

# elif Amount > balance:
#     print("insufficient funds")

# else:
#     print("payment successful")

# import random

# def process_withdrawal():
#     # Setup our "System" variables
#     account_balance = 50000  # Example balance
    
#     # Simulate a network check (90% chance of success, 10% chance of fail)
#     network_available = random.choice([True, True, True, False])

#     print("--- NASES WELFARE PAYMENT GATEWAY ---")
    
#     try:
#         amount = float(input("Enter amount to withdraw: "))
        
#         # 1. Network Check
#         if not network_available:
#             print("Status: Service temporarily unavailable. Check your network.")
        
#         # 2. Invalid Input Check
#         elif amount <= 0:
#             print("Error: Invalid account balance. Amount must be greater than 0.")
        
#         # 3. Insufficient Funds Check
#         elif amount > account_balance:
#             print(f"Error: Insufficient funds. Your balance is {account_balance}.")
            
#         # 4. Success
#         else:
#             account_balance -= amount
#             print("Status: Payment successful!")
#             print(f"Remaining Balance: {account_balance}")

#     except ValueError:
#         print("Error: Please enter a valid numerical amount.")

# # Run the system
# process_withdrawal()


# users = ["admin", "editor", "guest", "unknwon"]

# for user in users:
#     if user == "admin":
#         print ("Full access Granted")
#     elif user == "editor":
#         print("edit access granted")
#     elif user == "guest":
#         print("limited access grante")
#     else:
#         print("no access") 

#atm system 
# 
#create a function called welcome message 
#print welcome ekanem bassey
#then call the function 


# def welcome_message():
#     print("Welcome Ekanem Bassey")
# welcome_message()

#order notification system 
# def notify_user(name,status):
#     if status == "shipped":
#         print(f"Hello {name}, Your order has been shipped!")

#     elif status == "delivered":
#         print(f"Hello {name}, Your order has been delivered!")
#     elif status == "cancelled":
#         print(f"Hello {name}, Your order has been cancelled.")
#     elif status =="processing":
#         print(f"Hello {name}, Your order is being processed.")
#     else:
#         print(f"Hello {name}, Unknown order status.")

# notify_user("Ekanem", "shipped")
# notify_user("peace", "delivered")
# notify_user("john", "cancelled")
# notify_user("doe", "processing")


#create a student gradin system to takes in parameters like
#student scores
#student attendance
#assignment submitted
#condition are if the students score is gretaer or equal to 70 print excellent and grade a
#if score is gretaer than or equal to 60 print good and grade b
#if score is greater than or equal to 50 print fair and grade c

# def student_board(name, score):
#     if score >= 70:
#         print(f"Hello {name}, you have an excellent grade (A)!")
#     elif score >= 60:
#         print(f"Hello {name}, you have a good grade (B)!")
#     elif score >= 50:
#         print(f"Hello {name}, you have a fair grade (C)!")
#     else:
#         print(f"Hello {name}, you have a poor grade (D)!")
        
# class Car:
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color
# # usage 
# car1 = Car("Toyota", "Red")
# car2 = Car("Honda", "Blue")
# print(f"Car Brand: {car1.brand}, Car Color: {car1.color}")
# print(f"Car Brand: {car2.brand}, Car Color: {car2.color}")

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"\nBook Title: {self.title}, \nAuthor: {self.author}, \nPages: {self.pages}"
# usage
book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", 180)
book2 = Book("To Kill a Mockingbird", "Harper Lee", 281)
book3 = Book("The village Head master", "E. Ekanem", 300)
print(book1)
print(book2)  
print(book3)


# ASSIGNMENT
class Phone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def __str__(self):
        return f"Phone Brand: {self.brand}, Model: {self.model}, Price: {self.price}"

# Create three objects
phone1 = Phone("Apple", "iPhone 15", 1200)
phone2 = Phone("Samsung", "Galaxy S24", 1100)
phone3 = Phone("Tecno", "Camon 20", 300)

# Print out the details
print(phone1)
print(phone2)
print(phone3)


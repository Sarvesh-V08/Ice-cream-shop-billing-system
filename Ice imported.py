from datetime import datetime
import Icecream  

# Card Class (Moved to top to avoid NameError)
class card():
    def __init__(self, cardno, balance):
        self.cardno = cardno
        self.balance = balance

    def spent(self, amount):
        if amount > self.balance:
            print("Card Amount is insufficient")
        else:
            self.balance -= amount
            print(f"Purchase successful. Remaining Card Balance: Rs.{self.balance}")

    def showbalance(self, amount):
        self.balance -= amount
        print(f"Your Balance is {self.balance}")

# Log File Setup 
file = open("log.txt", "a")


user = {
    "sarvesh": "456",
    "praveen": "123",
    "sanjeevi": "444",
    "sanjay": "111"
}

icecreams = ("Cone", "Cup", "Stick", "Family_pack")
flavours = ("Vennila", "Chocolate", "Butter_scotch", "Strawberry")

# Welcome Message
Head = "Welcome to Icecream Shop".center(40, "*")
print(Head.upper())

# Menu Display
def display():
    showing = True
    while showing:
        method = input("\nEnter the Method (Order, Stock, Quit): ").lower()
        
        if method == "order" or method == "o":
            print("Starting Order Process...")
            Icecream.order()  # Order and receipt will be handled in sample.py

        elif method == "stock" or method == "st":
            print("Opening Stock Manager...")
            Icecream.stock()

        elif method == "quit" or method == "q":
            print("Exiting... Thank you!")
            showing = False

        else:
            print("Invalid option. Please choose Order, Stock, or Quit.")

# Login Flow
entering = True
while entering:
    login_prompt = input("Do you want to Login? (yes/no): ").lower()
    if login_prompt == "yes" or login_prompt == "y":
        print(f"You have logged in at: {datetime.now()}")

        Username = input("Enter your Username: ")
        Password = input("Enter your Password: ")

        if Username in user:
            if Password == user[Username]:
                print("✅ Login Successful,", Username)
                file.write(f"{datetime.now()} | {Username} | Login Successful\n")

                # ✅ card for user (can later be linked to their ID)
                user_card = card(1122, 2000)

                display()

            else:
                print("❌ Password Mismatch")
                file.write(f"{datetime.now()},{Username},Login Failed (Wrong Password)\n")
        else:
            print("❌  User not found")
            file.write(f"{datetime.now()},{Username},Login Failed (Unknown User)\n")
    else:
        entering = False

file.close()

 

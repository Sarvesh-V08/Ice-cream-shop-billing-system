# Global Variables
amount = 0
total_bill = 0

icecreams = ("Cone", "Cup", "Stick", "Family_pack")
flavours = ("Vennila", "Chocolate", "Butter_scotch", "Strawberry")

#  Order Function
def order():
    global total_bill # To update total around all orders

    def icecream(types, variety, sprinkles, offer, shop, m):
        global total_bill
        amount = 0  # Reset for every new order

        # Type Prices
        if types == "Cone" or types == "c":
            amount += 30
            print("Cone")
        elif types == "Cup" or types == "cu":
            amount += 40
            print("Cup")
        elif types == "Stick" or types == "s":
            amount += 45
            print("Stick")
        elif types == "Family_pack" or types == "fp":
            amount += 50
            print("Family Pack")
        else:
            print("Invalid type")
            return

        # Flavour Prices
        if variety == "Vennila" or variety == "v":
            amount += 10
            print("Vennila")
        elif variety == "Chocolate" or variety == "ch":
            amount += 20
            print("Chocolate")
        elif variety == "Butter_scotch" or variety == "bc":
            amount += 30
            print("Butter scotch")
        elif variety == "Strawberry" or variety == "sb":
            amount += 40
            print("Strawberry")
        else:
            print("Invalid flavour")
            return

        # Toppings
        if sprinkles == "Yes" or sprinkles == "y":
            amount += 20
            print("Toppings: Yes")
        else:
            print("Toppings: No")

        # Discount Code
        if offer == 456:
            amount -= 30
            print("Discount code accepted")
        else:
            print("Discount code not accepted")

        # Subtotal
        print(f"Subtotal for this order: Rs.{amount}")
        total_bill += amount

        # Payment
        if shop == "Cash" or shop == "cash":
            print("Amount Paid in Cash")
        elif shop == "Card" or shop == "card":
            if m  == "1122":
                print("Card Accepted, Amount Paid")
            else:
                print("Card Declined")
        else:
            print("Invalid payment method")

    # Ordering Loop
    displaying = True
    while displaying:
        # Show Types using loop
        print("\nIce Cream Types:")
        x = 1
        for i in icecreams:
            print(x, i)
            x += 1
        icecream_type = input("Enter the Type : ")

        # Show Flavours using loop
        print("\nAvailable Flavours:")
        y = 1
        for i in flavours:
            print(y, i)
            y += 1
        flavour = input("Enter the Flavour : ")

        toppings = input("Wheather Toppings needed (Yes/No): ")
        
        try: #exception handling error 
            discount = int(input("Enter if you have any Discount Code (or 0): "))
        
        except: #if try raises an error it runs
            discount = 0

        payment_method = input("Cash or Card for your Order : ")

        if payment_method == "Card" or payment_method == "card":
            card_no = input("Enter your Card Number : ")
        else:
            card_no = ""  # Not needed for cash


        # Process Order
        icecream(icecream_type, flavour, toppings, discount, payment_method, card_no)

        # Ask to continue
        process = input("\nDo you want to run again (yes/no)? : ")
        if process != "yes":
            displaying = False
            print(f"\n Total Bill for the session: Rs.{total_bill}")
            print("Thank you for visiting our Ice Cream Shop!")

# Stock Management
def stock():
    global icecreams
    global flavours
    playing = True
    while playing:
        extras = input("Do you want to add icecream, flavours or Quit : ")
        if extras == "icecream" or extras == "i":
            icet = input("What type would you like to add : ")
            icecreams = list(icecreams)
            icecreams.append(icet)
            icecreams = tuple(icecreams)
            print("Updated icecream types:", icecreams)

        elif extras == "flavours" or extras == "f":
            icef = input("What flavour would you like to add : ")
            flavours = list(flavours)
            flavours.append(icef)
            flavours = tuple(flavours)
            print("Updated flavours:", flavours)

        elif extras == "Quit" or extras == "q":
            playing = False

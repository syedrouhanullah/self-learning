print("Welcome To Zephyx Gaming Cafe")

print("1. Minecraft - 200 PKR per hour")
print("2. Valorant - 250 PKR per hour")
print("3. GTA 5 - 300 PKR per hour")
print("4. Exit")

choice = int(input("Select game: "))

if choice == 1:
    game = "Minecraft"
    price = 200
elif choice == 2:
    game = "Valorant"
    price = 250
elif choice == 3:
    game = "GTA 5"
    price = 300
elif choice == 4:
    print("Thank you for visiting!")
    exit()
else:
    print("Invalid choice")
    exit()

name = input("Enter customer name: ")
hours = int(input("Enter gaming hours: "))

total = price * hours

if hours >= 5:
    discount = total * 0.10
elif hours >= 4:
    discount = total * 0.15
else:
    discount = 0

membership = input("Do you have membership? yes/no: ")

if membership == "yes":
    member_discount = total * 0.05
else:
    member_discount = 0

final_bill = total - discount - member_discount

print("\n----- CUSTOMER RECEIPT -----")
print("Customer:", name)
print("Game:", game)
print("Hours:", hours)
print("Total:", total)
print("Gaming Discount:", discount)
print("Membership Discount:", member_discount)
print("Final Bill:", final_bill)
print("Thank you for visiting Zephyx Gaming Cafe!")
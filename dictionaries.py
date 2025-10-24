import json
food_drink = {
    "pizza" : 5.50, 
    "nachos" : 4.75,
    "popcorn" : 6.25,
    "fries" : 3.50, 
    "chips" :  2.00, 
    "pretzel" : 3.50, 
    "soda" : 2.75, 
    "lemonade" : 3.00
}

print("-------- MENU --------")
    
for key, value in food_drink.items():
    print(f"{key.ljust(12)} : ${value:.2f}")
print("-" * 21)
def format_money(amount):
    return f"${amount:.2f}"
cart = []
while True:
    item = input("Enter an item from the menu (or 'q' to quit): ").lower()
    if item == 'q':
        print("\n----- YOUR ORDER -----")
        break
    elif item in food_drink:
        cart.append(item)
        print(f"Added {item} to your cart.")
    else:
        print("Item is not in menu.")
if cart:
    total = 0
    for item in cart:
        price = food_drink[item]
        total += price
        print(f"{item}")
    print("-" * 22)
    print(f"TOTAL: {format_money(total)}")




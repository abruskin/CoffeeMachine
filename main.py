from data import MENU, resources, sales

continue_making_coffee = True
def enough_resources(selection):
    if MENU[selection]["ingredients"]["water"] > resources["water"]:
        return False
    if selection != "espresso" and MENU[selection]["ingredients"]["milk"] > resources["milk"]:
        return False
    if MENU[selection]["ingredients"]["coffee"] > resources["coffee"]:
        return False
    else :
        return True

def missing_ingredient(selection):
    if MENU[selection]["ingredients"]["water"] > resources["water"]:
        return "water"
    if selection != "espresso" and MENU[selection]["ingredients"]["milk"] > resources["milk"]:
        return "milk"
    if MENU[selection]["ingredients"]["coffee"] > resources["coffee"]:
        return "coffee"
    else :
        return "ERROR"

def handle_payment(selection):
    price = MENU[selection]["cost"]
    print(f"That will be ${price}. Please insert coins to pay.")
    qty_quarters = int(input("How many quarters?"))
    qty_dimes = int(input("How many dimes?"))
    qty_nickels = int(input("How many nickels?"))
    qty_pennies = int(input("How many pennies?"))
    total_paid = qty_quarters * .25 + qty_dimes * .1 + qty_nickels * .05 + qty_pennies*.01

    if total_paid < price:
        print("Sorry, that's not enough money. Money refunded.")
        is_paid = False
    elif total_paid > price:
        change_due = total_paid - price
        print(f"Your change is {change_due}")
        is_paid = True
    else:
        print("paid exactly the right amount, no change needed")
        is_paid = True
    return is_paid

def print_report():
    print(resources, sales)

def turn_off():
    quit()

def refill():
    ingredient = input("Ingredient to be replenished:")
    quantity = int(input("Quantity to be replenished"))

    resources[ingredient] += quantity

def make_selection():
    selection = input("What would you like? (espresso/latte/cappuccino)")
    if selection == "report":
        print_report()
    elif selection == "refill":
        refill()
    elif selection == "off":
        turn_off()
    else :
       pass
    return selection

def make_drink(selection):
    if selection == "report" or selection == "refill":
       pass
    elif handle_payment(selection) and enough_resources(selection):
        resources["money"] += MENU[selection]["cost"]
        resources["water"] -= MENU[selection]["ingredients"]["water"]
        resources["coffee"] -= MENU[selection]["ingredients"]["coffee"]
        if selection != "espresso":
            resources["milk"] -= MENU[selection]["ingredients"]["milk"]
        sales[selection] += 1
        print("Here's your drink! ☕")
    elif not enough_resources(selection):
        print(f"Sorry, there is not enough {missing_ingredient(selection)}")

while continue_making_coffee:
    selection = make_selection()
    make_drink(selection)






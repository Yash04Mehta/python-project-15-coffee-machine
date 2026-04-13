MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk": 0,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

profit = 0

def format_data(data):
    water = data["water"]
    milk = data["milk"]
    coffee = data["coffee"]
    return f"Water: {water}ml \nMilk: {milk}ml \nCoffee: {coffee}g \nMoney: ${profit}"

format_data(resources)

def check_resources(user_input):
    for item in MENU[user_input]["ingredients"]:
        if resources[item] < MENU[user_input]["ingredients"][item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True


def calculate_change(user_input):
    global profit
    change = 0.0
    print("Please insert coins.")
    quarters = float(input("how many quarters?: "))
    dimes = float(input("how many dimes?: "))
    nickles = float(input("how many nickles?: "))
    pennies = float(input("how many pennies?: "))
    user_coins = pennies * 0.01 + nickles * 0.05 + dimes * 0.10 + quarters * 0.25
    dollars = float(MENU[user_input]["cost"])
    if dollars <= user_coins:
        change = user_coins - dollars
        profit += dollars
        print(f"Here is ${change} in change.")
        return True
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False

def make_coffee(user_input):
    resources["water"] = resources["water"] - MENU[user_input]["ingredients"]["water"]
    resources["milk"] = resources["milk"] - MENU[user_input]["ingredients"]["milk"]
    resources["coffee"] = resources["coffee"] - MENU[user_input]["ingredients"]["coffee"]


coffee_machine = True
while coffee_machine:
    choice = input("What would you like? (espresso/latte/cappuccino): ")
    if choice == "report":
        print(format_data(resources))
    elif choice == "off":
        coffee_machine = False
    else:
        if check_resources(choice):
            if calculate_change(choice):
                make_coffee(choice)
                print(f"Here is your {choice}.")

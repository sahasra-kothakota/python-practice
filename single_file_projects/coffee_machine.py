MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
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

money_earned = 0
machine_on = True

while machine_on == True:
    user_input = input("What would you like? (espresso/latte/cappuccino): ").lower()
    if user_input == "off":
        break
    
    elif user_input == "report":
         print(f"Water: {resources['water']}ml\nMilk: {resources['milk']}ml\nCoffee: {resources['coffee']}g\nMoney: ${money_earned}")

# ESPRESSO🔽
    
    elif user_input == "espresso":
        drink_ingredients = MENU["espresso"]["ingredients"]

        if drink_ingredients["water"] > resources ["water"]:
            print("❌Sorry there is not enough Water❌")
        
        elif drink_ingredients["coffee"] > resources["coffee"]:
            print("❌Sorry there is not enough Coffee❌")

        else:
            print("we have enough resources.Please insert your coins")
            quarters = int(input("How many quarters?: "))
            dimes = int(input("How many dimes?: "))
            nickels = int(input("How many nickels?: "))
            pennies = int(input("How many pennies?: "))
            total_inserted = (quarters*0.25) + (dimes * 0.10) + (nickels * 0.05) + (pennies * 0.01)
            espresso_cost = MENU["espresso"]["cost"]
            if espresso_cost > total_inserted:
                print("❌Sorry,not enough money.❌Money refunded")
            
            elif espresso_cost < total_inserted:
                change =total_inserted - espresso_cost
                print("Alright,here is your espresso☕(●'◡'●)")
                print(f"and there's your change ${round(change,2)}")
                money_earned += espresso_cost
                resources["water"] -= drink_ingredients["water"]
                resources["coffee"] -= drink_ingredients["coffee"]

            
            else:
                print("Alright,here is your espresso☕(●'◡'●)")
                money_earned += espresso_cost
                resources["water"] -= drink_ingredients["water"]
                resources["coffee"] -= drink_ingredients["coffee"]

# LATTE🔽

    elif user_input == "latte":
        drink_ingredients = MENU["latte"]["ingredients"]

        if drink_ingredients["water"] > resources ["water"]:
            print("❌Sorry there is not enough Water❌")
        
        elif drink_ingredients["coffee"] > resources["coffee"]:
            print("❌Sorry there is not enough Coffee❌")

        elif drink_ingredients["milk"] > resources["milk"]:
            print("❌Sorry there is not enough Milk❌")

        else:
            print("we have enough resources.Please insert your coins")
            quarters = int(input("How many quarters?: "))
            dimes = int(input("How many dimes?: "))
            nickels = int(input("How many nickels?: "))
            pennies = int(input("How many pennies?: "))
            total_inserted = (quarters*0.25) + (dimes * 0.10) + (nickels * 0.05) + (pennies * 0.01)
            latte_cost = MENU["latte"]["cost"]
            if latte_cost > total_inserted:
                print("❌Sorry,not enough money.❌Money refunded")
            
            elif latte_cost < total_inserted:
                change =total_inserted - latte_cost
                print("Alright,here is your latte☕(●'◡'●)")
                print(f"and there's your change ${round(change,2)}")
                money_earned += latte_cost
                resources["water"] -= drink_ingredients["water"]
                resources["milk"] -= drink_ingredients["milk"]
                resources["coffee"] -= drink_ingredients["coffee"]
            
            else:
                print("Alright,here is your latte☕(●'◡'●)")
                money_earned += latte_cost
                resources["water"] -= drink_ingredients["water"]
                resources["milk"] -= drink_ingredients["milk"]
                resources["coffee"] -= drink_ingredients["coffee"]

# CAPPUCCINO🔽

    elif user_input == "cappuccino":
        drink_ingredients = MENU["cappuccino"]["ingredients"]

        if drink_ingredients["water"] > resources ["water"]:
            print("❌Sorry there is not enough Water❌")
        
        elif drink_ingredients["coffee"] > resources["coffee"]:
            print("❌Sorry there is not enough Coffee❌")

        elif drink_ingredients["milk"] > resources["milk"]:
            print("❌Sorry there is not enough Milk❌")

        else:
            print("we have enough resources.Please insert your coins")
            quarters = int(input("How many quarters?: "))
            dimes = int(input("How many dimes?: "))
            nickels = int(input("How many nickels?: "))
            pennies = int(input("How many pennies?: "))
            total_inserted = (quarters*0.25) + (dimes * 0.10) + (nickels * 0.05) + (pennies * 0.01)
            cappuccino_cost = MENU["cappuccino"]["cost"]
            if cappuccino_cost > total_inserted:
                print("❌Sorry,not enough money.❌Money refunded")
            
            elif cappuccino_cost < total_inserted:
                change =total_inserted - cappuccino_cost
                print("Alright,here is your cappuccino☕(●'◡'●)")
                print(f"and there's your change ${round(change,2)}")
                money_earned += cappuccino_cost
                resources["water"] -= drink_ingredients["water"]
                resources["milk"] -= drink_ingredients["milk"]
                resources["coffee"] -= drink_ingredients["coffee"]
            
            else:
                print("Alright,here is your cappuccino☕(●'◡'●)")
                money_earned += cappuccino_cost
                resources["water"] -= drink_ingredients["water"]
                resources["milk"] -= drink_ingredients["milk"]
                resources["coffee"] -= drink_ingredients["coffee"]
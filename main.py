from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()

start_order = "on"
while start_order != "off":
    start_order = input(f"What would you like to order? {menu.get_items()}\n").lower()
    if start_order == "report":
        coffee_maker.report()
        money_machine.report()
    else:
        user_drink = menu.find_drink(start_order)
        if coffee_maker.is_resource_sufficient(user_drink):
            if money_machine.make_payment(user_drink.cost):
                coffee_maker.make_coffee(user_drink)

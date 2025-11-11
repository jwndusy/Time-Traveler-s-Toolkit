import datetime as dt
from decimal import Decimal
from random import randint, choice
import custom_module

print(f"Today's date: {dt.date.today()}")
print(f"Current time: {dt.datetime.now().time()}")

current_year = dt.date.today().year
target_year = randint(100, 2500)

destination = ["London", "Korea", "Athena", "Rome", "Mesopotamia"]
selected_destination = choice(destination)

base_cost = Decimal("1000.00")
year_difference = abs(current_year - target_year)
final_cost = base_cost + Decimal(str(year_difference))
round_cost = round(final_cost, 2)
rounded_final_cost = "Final cost: $" + str(round_cost)

message = custom_module.generate_time_travel_message(target_year, selected_destination, round_cost)
print(message)
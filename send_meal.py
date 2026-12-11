
import json
import sys
import random

# Fix Vietnamese character encoding on Windows
sys.stdout.reconfigure(encoding="utf-8")

# Load JSON file
with open("meals.json", "r", encoding="utf-8") as file:
    meals = json.load(file)

# Random meal recommendation
def get_breakfast():
    return random.choice(meals["breakfast"])

def get_lunch():
    return random.choice(meals["lunch"])

def get_dinner():
    return random.choice(meals["dinner"])

def pick_meal(meal_type):
    if meal_type == "breakfast":
        return get_breakfast()
    elif meal_type == "lunch":
        return get_lunch()
    else:
        return get_dinner()

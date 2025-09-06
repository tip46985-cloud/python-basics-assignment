# ===============================================
# Assignment: Python Basics Practice
# ===============================================

# 1. Showcase Your Dance Moves!
# ------------------------------

# Task 1: Code Correction
weather = "sunny"

if weather == "sunny":
    print("Wear sunglasses!")
else:
    print("Take an umbrella!")

# Task 2: Your Mood Today
mood = input("How are you feeling today? (happy/sad): ")

if mood.lower() == "happy":
    print("That's great to hear!")
elif mood.lower() == "sad":
    print("I hope your day gets better!")
else:
    print("Thanks for sharing how you feel!")


# 2. Python Naming Convention Practice
# -------------------------------------

# Corrected variable and constant names
pi_value = 3.14        # lowercase with underscore
user_age = 25          # lowercase with underscore
user_location = "New York"  # already fine
MAX_LIMIT = 1000       # constants use all caps with underscore

print("\n--- Naming Convention Variables ---")
print("Pi Value:", pi_value)
print("User Age:", user_age)
print("User Location:", user_location)
print("Max Limit:", MAX_LIMIT)


# 3. Arithmetic Operations in Daily Life
# ---------------------------------------

# Task 1: Grocery Store Math
bread_price = 2.50
peanut_butter_price = 3.75
jelly_price = 2.25

total_cost = bread_price + peanut_butter_price + jelly_price
print("\n--- Grocery Store Math ---")
print("Total cost of bread, peanut butter, and jelly: $", total_cost)

# Task 2: Bank Interest
initial_amount = 10000
interest_rate = 0.07  # 7%

final_amount = initial_amount * (1 + interest_rate)
print("\n--- Bank Interest ---")
print("Initial Amount: $", initial_amount)
print("Final Amount after 1 year at 7% interest: $", final_amount)

# print("Welcome to Abeezy's Pizza Inn")
# input("What size of Pizza do you want? Small, Medium or Large. ")
# add_pepperoni = input("Do you want pepperoni? Yes or No.")
# extra_cheese = input("Do you want cheese? Yes or No.")


# # Small: $15
# # Medium: $25
# # Large: $35

# # Pepperoni for small pizza : $2
# # Pepperoni for medium or large pizza : $3
 
# # Extra cheese : $1

# bill = 0
# size = small 


# if size =="Small" :
#  bill = bill + 15

# elif size == "Medium":
#  bill = bill + 25

# elif size == "Large":
#  bill =bill + 35

# else:
#  bill > 35

# if add_pepperoni == "Yes":
#  if size  == "Small":
#   bill = bill + 2
# else:
#  bill = bill + 3

# if extra_cheese == "Yes":
#  bill = bill + 1

# print(f"Your total bill ${bill}")










print("Welcome to Abeezy's Pizza Inn")

# Pizza prices
small_price = 15
medium_price = 25
large_price = 35

bill = 0

# User inputs
size = input("What size of Pizza do you want? Small, Medium or Large? ").lower()
add_pepperoni = input("Do you want pepperoni? Yes or No? ").lower()
extra_cheese = input("Do you want cheese? Yes or No? ").lower()

# Calculate pizza size price
if size == "small":
    bill += small_price
    if add_pepperoni == "yes":
        bill += 2

elif size == "medium":
    bill += medium_price
    if add_pepperoni == "yes":
        bill += 3

elif size == "large":
    bill += large_price
    if add_pepperoni == "yes":
        bill += 3

else:
    print("Invalid pizza size selected.")

# Add extra cheese price
if extra_cheese == "yes":
    bill += 1

# Final bill
print(f"Your final bill is: ${bill}")
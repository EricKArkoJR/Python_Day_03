print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
print(height)

if height >= 120:
 print("You can ride the rollercoaster.")
 age = int(input("What is your age? "))
 if age < 12:
  print("You have to pay $10.")
 elif  age <= 18 :
  print("You have to pay $20.")
 else:
  print("You have to pay $30.")

else:
 print("You gotta wait till Puberty, or after I guess depending on your genes. ")
print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill=0

if height >= 120:
 print("You can ride the rollercoaster.")
 age = int(input("What is your age? "))

 if age < 12:
  bill = 10
  print("Children's tickets are $10.")
  wants_photo = input("Do you want a photo taken? Yes or No.")
  if wants_photo == "Yes":
   bill = bill +  5
  

 elif  age <= 18 :
  bill = 20
  print("Youth tickets are $20.")
  wants_photo = input("Do you want a photo taken? Yes or No.")
  if wants_photo == "Yes":
   bill = bill +  5
  


 else:
  bill = 30
  print("Adult tickets are $30.")

  wants_photo = input("Do you want a photo taken? Yes or No.")
  if wants_photo == "Yes":
   bill = bill +  5
  
 print(f"Your total bill is ${bill}")

else:
 print("You gotta wait till Puberty, or after I guess depending on your genes. ")

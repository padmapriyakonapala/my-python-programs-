print("welcometo indian railways ticket booking platform")
print("1.chennai-2500:")
print("2.mumbai-4500:")
print("3.tirupati-1500:")
print("4.banglore-3500:")
print("5.exit:")
#enter passenger details
name=input("enter your name:")
age=int(input("enter your age:"))
gender=input("enter the gender:")
location=input("enter the location:")
booking_date=input("enter the booking date:")
return_date=input("enter the return date:")
no_of_people=int(input("enter no.of people travelling))
#display passenger details
print("\n passenger details")
print("Name:",name)
print("Age:",age)
print("Gender:",gender)
print("Location:",location)
print("Booking date:",booking_date)
print("Return date:",return_date)
print(No.of.people:",no_of_people)
#ticket booking 
choice=int(input("enter your choice:"))
if choice==1:
  cost=2500*no_of_people
  print("Destination:chennai")
elif choice==2:
  cost=4500*no_of_people
  print("Destination:mumbai")
 elif choice==3:
  cost=1500*no_of_people
  print("Destination:tirupati")
elif choice==4:
  cost=3500*no_of_people
  print("Destination:banglore")
elif choice==5:
  print("thank you!")
  print("booking cancelled.")
  cost=0
else:
  print("invalid choice")
  cost=0
#display total amount
if choice>=1andchoice<=4:
total_amount=cost
print("total amount",total_amount)
print("thank you for ticket booking from indian railways")
  print("invalid choice")

                       

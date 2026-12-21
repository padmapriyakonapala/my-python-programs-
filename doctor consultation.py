#doctor consultation by patient
 print("choose the type of doctor:")
 print("1.general doctor-₹500")
 print("2.specialist-₹1000")
 print("3.emergency-₹2000")
Choice=int(input("enter your choice:"))
Name=input("enter name:"))
Age=int(input("enter age:"))
Disease=input("enter disease name")
print("Name",Name)
print("Age",Age)
print("Disease",Disease)
if Age>=60:
  Discount=20
else:
  Discount=0
print("enter the details for the treatment")
print("Discount",Discount,"%")
if Choice==1:
  fee=500
elif Choice==2:
  fee=1000
elif Choice==3:
  fee=2000
else:
  print("invalid choice:")
  exit()
  final_fee=fee-(fee*Discount/100)
  print("doctor fee:₹",fee)
  print("final fee after discount:₹",final_fee)


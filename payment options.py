print("payment options:")
print("1.upi payment")
print("2.Gpay")
print("3.cash")
amount=float(input("enter the amount:"))
choice=int(input("enter your choice:"))
if choice==1:
print("you choose upi payment")
discount=amount*5/100
print("5% discount on upi payment")
total_amount=amount-discount
print("Discount",discount)
print("Total_amount=",total_amount)
elif choice==2:
print("you choose gpay")
discount=amount*3/100
print("3% discount on gpay")
total_amount=amount-discount
print("Discount",discount)
print("Total_amount=",total_amount)
elif choice==3:
print("you choose cash")
print("no discount")
discount=0
total_amount=amount
print("total amount=",total_amount)
else:
print("invalid choice")

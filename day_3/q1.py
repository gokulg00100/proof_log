print("Phoenix Auto Spa")
print("\n")
print("Receipt")
print("\n") 

name =input("Customer name : ")
model= input("Vehicle model : ")
reg_num = input("Reg number : ")
num_wash_per_month = input("Wash per month : ")
num_wash_per_month = int(num_wash_per_month)
price_per_wash = input("Price per wash : ")
price_per_wash = int(price_per_wash)
discount = 200

sub_total = num_wash_per_month * price_per_wash
total = sub_total - discount
print("\n")
print(f"Customer name = {name} ")
print(f"Vehicle = {model} ")
print(f"Reg Num = {reg_num} ")
print(f"Wash per month : {num_wash_per_month}")
print(f"Price per wash : {price_per_wash}")
print(f"Sub total : {sub_total} ")
print(f"Discount : {discount}")
print(f"Grand total : {total}")
print("\n")
print("THANK YOU VISIT AGAIN ")

 
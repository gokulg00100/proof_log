name = "Rahul"
car = "Baleno"
reg_num = "KL22C4410"
ceramic_coating = "15000"
ceramic_coating = int(ceramic_coating)
discount = 1500
price_after_discount = (ceramic_coating - discount)
gst_rate = 18
gst = (price_after_discount * gst_rate / 100)
loyalty_points = 40

print("Phoenix Auto Spa")
print("Receipt")
print(f"Customer name = {name}")
print(f"Vehicle model = {car}")
print(f"Registration number = {reg_num}")
print(f"Ceramic coating = {ceramic_coating}")
print(f"Christmas discount = {discount}")
print(f"Price after discount = {price_after_discount}")
print(f"GST({gst_rate} %) = {gst:.2f}")
print(f"Total = {price_after_discount + gst:.2f}")
print(f"Loyalty points remaining = {loyalty_points + 50}")
print("Check our ceramic coating maintenance and other details in our website https://phoenixautospa.in")
print("Thank you visit again")


p_name = str(input("Enter product name: "))
p_price = float(input("Enter product price: "))
q = int(input("Enter quantity: "))

org_bill = q*p_price
f_bill = org_bill - dis_amount
print(f"Original Bill: {org_bill}")

dis = float(input("Enter discount percentage: ")) 
dis_amount = org_bill*dis/100

print(f"Discount Amount: {dis_amount}")
print(f"Final Bill: {f_bill}")
print(f"Free delivery: {f_bill>1000}")

p_name = str(input("Enter product name: "))
p_price = float(input("Enter product price: "))
q = int(input("Enter quantity: "))
dis = float(input("Enter discount percentage: ")) 

org_bill = q*p_price
dis_amount = org_bill*dis/100
f_bill = org_bill - dis_amount

print(f"Original Bill: {org_bill}")
print(f"Discount Amount: {dis_amount}")
print(f"Final Bill: {f_bill}")
print(f"Free delivery: {f_bill>1000}")

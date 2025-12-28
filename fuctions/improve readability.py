def calculate_bill(cups,price_per_cups):
     return cups * price_per_cups

tot_al = calculate_bill(5,2.5)
print(tot_al)

print("order for table 1:", calculate_bill(3,3.0))
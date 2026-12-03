amount = float(input("Amount (den): "))
rate = float(input("Yearly rate (%): "))
years = float(input("Years: "))

monthly_rate = rate / 100 / 12
months = years * 12
if monthly_rate == 0:
    monthly_payment = amount / (years * 12)
else:
    monthly_payment = amount * monthly_rate / (1 - (1 + monthly_rate) ** (-months))
    
total_paid = monthly_payment * months
total_interest = total_paid - amount

print(f"{'Monthly payment:':<17}{monthly_payment:>12,.2f} den") 
print(f"{'Total paid:':<17}{total_paid:>12,.2f} den")
print(f"{'Total interest:':<17}{total_interest:>12,.2f} den")
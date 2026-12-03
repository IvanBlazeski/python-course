amount = 1234567.891
ratio = 0.4567
n = 255

print(f"{'Currency':<17}{amount:>12,.2f}")
print(f"{'Percent':<17}{ratio:>12.1%}")
print(f"{'Scientific':<17}{amount:>12.3e}")
print(f"{'Binary (255)':<17}{n:>12b}")
print(f"{'Hex (255)':<17}{n:>#12x}")
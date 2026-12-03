number = 2 ** 1000

digit_sum = 0

for ch in str(number):
    digit_sum += int(ch)

factorial = 1
for i in range(1,101):
    factorial *= i

fact_digit_sum = 0
for ch in str(factorial):
    fact_digit_sum += int(ch)

print(f"Digit sum of 2**1000: {digit_sum}")
print(f"Digit sum of 100!:    {fact_digit_sum}")

print(f"100! = {factorial}")

# --- Comparison with Java (see NoOverflow.java) ---
# Python: 13 lines, Java: 20 lines (without comments and blank lines)
# Python ints never overflow; Java needs BigInteger and method calls (.pow, .multiply).
text = input("Order: ")
parts = text.split(",")

total = 0

for part in parts:
    part = part.strip()
    try:
        words = part.split()
        name = words[0]
        price = float(words[1])
        if len(words) == 3:
            if not words[2].startswith("x"):
                raise ValueError("quantity must start with 'x'")
            quantity = int(words[2][1:])
        else:
            quantity = 1
    except (ValueError, IndexError):
        print(f"Invalid input: '{part}'")
    else:
        line_total = price * quantity
        total += line_total

        print(f"{name:<10} {quantity:>3} x {price:>8.2f} = {line_total:>9.2f}")

print(f"{'TOTAL':<28}{total:>9.2f}")
    
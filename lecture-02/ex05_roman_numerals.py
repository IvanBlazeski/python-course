PAIRS = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]

VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def to_roman(n):
    """Convert an integer 1-3999 to a Roman numeral."""
    result = ""
    for value, symbol in PAIRS:
        while n >= value:
            result += symbol
            n -= value
    return result


def from_roman(text):
    """Convert a Roman numeral to an integer, or return None if it is invalid."""
    text = text.upper()
    if not text or any(ch not in VALUES for ch in text):
        return None

    total = 0
    for i, ch in enumerate(text):
        value = VALUES[ch]
        if i + 1 < len(text) and VALUES[text[i + 1]] > value:
            total -= value        # smaller before bigger: subtract (IV, CM)
        else:
            total += value

    # Valid only if converting back gives exactly the same text.
    # This rejects IIII (-> 4 -> IV) and VX (-> 5 -> V).
    if not (1 <= total <= 3999) or to_roman(total) != text:
        return None
    return total


user_input = input("Number or Roman numeral: ").strip()

if user_input.isdigit():
    n = int(user_input)
    if 1 <= n <= 3999:
        print(f"{n} -> {to_roman(n)}")
    else:
        print(f"{n} -> invalid: must be 1-3999")
else:
    n = from_roman(user_input)
    if n is None:
        print(f"{user_input} -> invalid Roman numeral")
    else:
        print(f"{user_input.upper()} -> {n}")
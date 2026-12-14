import random


def encode(text):
    """Run-length encode: "aaabccdddd" -> "a3b1c2d4"."""
    if not text:
        return ""
    result = ""
    current = text[0]
    count = 1
    for ch in text[1:]:
        if ch == current:
            count += 1
        else:
            result += current + str(count)
            current = ch
            count = 1
    result += current + str(count)      # don't forget the last group
    return result


def decode(code):
    """Reverse of encode: "a3b1c2d4" -> "aaabccdddd", "x12" -> 12 x's."""
    result = ""
    letter = ""
    digits = ""
    for ch in code:
        if ch.isdigit():
            digits += ch                 
        else:
            if letter:
                result += letter * int(digits)
            letter = ch
            digits = ""
    if letter:
        result += letter * int(digits)   # the last group
    return result


print(encode("aaabccdddd"))   
print(decode("a3b1c2d4"))     
print(decode("x12"))          
print(encode("x" * 12))       

# Round trip: decode(encode(s)) must give back s, for 1000 random strings
for _ in range(1000):
    length = random.randint(0, 30)
    s = "".join(random.choice("abc") for _ in range(length))
    assert decode(encode(s)) == s, f"Failed for {s!r}"
print("All 1000 round trips passed")
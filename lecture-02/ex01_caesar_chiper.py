def caesar(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            if ch.islower():
                base = ord('a')
            else:
                base = ord('A')
            position = ord(ch) - base
            new_ch = chr((position + shift) % 26 + base)
        else:
            new_ch = ch
        result += new_ch
    return result


encrypted = caesar("Hello, World!", 3)
print(encrypted)                     # Khoor, Zruog!
print(caesar(encrypted, -3))         # Hello, World!
print(caesar("Hello, World!", 29))   # Khoor, Zruog!
print(caesar("Hello, World!", -23))  # Khoor, Zruog!
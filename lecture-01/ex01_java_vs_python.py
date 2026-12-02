# "3" * 3
# my guess (Python): 33
# my guess (Java): * don't work with strings
# actual: 333
# why: String multiplication in Python repeats the string a specified number of times. In this case, "3" is repeated 3 times, resulting in "333". In Java, multiplying a string by an integer is not allowed, which is why it doesn't work there.
print('"3" * 3 =', "3" * 3)

# 7 / 2
# my guess (Python): 3.5
# my guess (Java): 4
# actual: 3.5
# why: In Python, the division operator (/) performs floating-point division, which means it returns a float result even if both operands are integers. In Java, the division operator (/) performs integer division when both operands are integers, which truncates the decimal part and returns an integer result. Therefore, in Python, 7 / 2 results in 3.5, while in Java, it would result in 3.
print('7 / 2 =', 7 / 2)


# 7 // -2
# my guess (Python): -4
# my guess (Java): -3
# actual: -4
# why: In Python, the floor division operator (//) performs floor division, which means it returns the largest integer less than or equal to the division result. In this case, 7 // -2 results in -4. Java has no // operator; 7 / -2 truncates toward zero, giving -3.
print('7 // -2 =', 7 // -2)

# -7 % 3
# my guess (Python): 2
# my guess (Java): 2
# actual: 2
# why: In Python, the modulo operator (%) returns the remainder of the division, and it takes the sign of the divisor. In this case, -7 % 3 results in 2.
print('-7 % 3 =', -7 % 3)

# 0.1 + 0.2 == 0.3
# my guess (Python): False
# my guess (Java): False
# actual: False
# why: In both Python and Java, floating-point arithmetic can lead to precision issues due to the way numbers are represented in binary. The result of 0.1 + 0.2 is not exactly equal to 0.3, which is why the comparison returns False.
print('0.1 + 0.2 == 0.3 =', 0.1 + 0.2 == 0.3)

# bool ("False")
# my guess (Python): False
# my guess (Java): False
# actual: True
# why: In Python, the bool() function converts a value to a Boolean value. Any non-empty string is considered True, so bool("False") returns True. In Java, Boolean.parseBoolean() reads the text: only "true" (any case) gives true, so parseBoolean("False") is false. Python never reads the text, only checks if it's empty.

print('bool("False") =', bool("False"))

# "10" > "9"
# my guess (Python): False
# my guess (Java): False
# actual: False
# why: In both Python and Java, strings are compared lexicographically, character by character by Unicode value. "1" comes before "9", so "10" is less than "9". In Java, > doesn't work on strings (it doesn't compile); the closest is "10".compareTo("9"), which returns a negative number (so "10" is not greater).
print('"10" > "9" =', "10" > "9")

# round(2.5)
# my guess (Python): 2
# my guess (Java): 3
# actual: 2
# why: In Python, the round() function rounds to the nearest even number when the number is exactly halfway between two integers. In this case, 2.5 is rounded to 2. In Java, the Math.round() method rounds to the nearest integer, and it rounds up when the number is exactly halfway between two integers. Therefore, in Java, 2.5 would be rounded to 3.
print('round(2.5) =', round(2.5))

# 2 ** 100
# my guess (Python): a very big exact integer
# my guess (Java): overflow, long can't hold it
# actual: 1267650600228229401496703205376
# why: In Python, the ** operator is used for exponentiation, and it can handle arbitrarily large integers. In Java, the Math.pow() method can also be used for exponentiation, but it returns a double value, which may not be able to represent very large integers accurately.
print('2 ** 100 =', 2 ** 100)

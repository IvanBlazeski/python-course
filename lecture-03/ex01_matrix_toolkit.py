def pretty_print(m):
    """Print a matrix with aligned columns."""
    width = max(len(str(x)) for row in m for x in row)
    for row in m:
        print(" ".join(f"{x:>{width}}" for x in row))


def transpose(m):
    """Return a new matrix where rows become columns."""
    return [list(col) for col in zip(*m)]


def multiply(a, b):
    """Multiply matrix a by matrix b."""
    if len(a[0]) != len(b):
        raise ValueError(
            f"cannot multiply {len(a)}x{len(a[0])} by {len(b)}x{len(b[0])}: "
            "columns of the first must equal rows of the second"
        )

    b_cols = transpose(b)
    result = []
    for row in a:
        new_row = []
        for col in b_cols:
            new_row.append(sum(x * y for x, y in zip(row, col)))
        result.append(new_row)
    return result


a = [[1, 2], [3, 4]]
b = [[5, 6], [7, 8]]

print("A:")
pretty_print(a)
print("Transpose of A:")
pretty_print(transpose(a))
print("A x B:")
pretty_print(multiply(a, b))
print(multiply(a, b) == [[19, 22], [43, 50]])   # True

try:
    multiply([[1, 2, 3]], [[1, 2]])
except ValueError as e:
    print(f"Error: {e}")
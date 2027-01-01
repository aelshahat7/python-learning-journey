"""Calculate integer powers recursively, including negative exponents."""


def power(base, exponent):
    """Return base raised to exponent using recursive multiplication."""
    if exponent == 0:
        return 1
    if exponent > 0:
        return base * power(base, exponent - 1)
    if exponent < 0:
        return (1 / base) * power(base, exponent + 1)
    return None


print(power(2, 4))
print(power(3, 2))  # 9
print(power(5, 1))  # 5
print(power(7, 0))  # 1
print(power(2, -4))

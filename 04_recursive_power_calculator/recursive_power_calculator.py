def power(base, exponent):
    if exponent==0:
        return 1
    if exponent>0:
        return base*power(base, exponent-1)
    if exponent<0:
        return (1/base)*power(base, exponent+1)

print(power(2, 4))   
print(power(3, 2))  # 9
print(power(5, 1))  # 5
print(power(7, 0))  # 1
print(power(2, -4))
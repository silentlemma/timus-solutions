from decimal import Decimal, getcontext

# At step 18 the value is below 2**131072 < 10**40960.
# All products are exact at this precision. Keeping the digits in decimal
# also avoids the digit limit and repeated conversion of binary integers.
DECIMAL_PRECISION = 40960
getcontext().prec = DECIMAL_PRECISION
count = int(input())
value = Decimal(2)
print(value)
for _ in range(1, count):
    value = value * (value - 1) + 1
    print(value)

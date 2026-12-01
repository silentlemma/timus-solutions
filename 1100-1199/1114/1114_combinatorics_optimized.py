from sys import stdin, stdout

boxes, red, blue = map(int, stdin.read().split())
answer = 1
for balls in (red, blue):
    # Completed coefficients fit 32 bits; multiplication before division may not.
    # The final product can exceed signed 64 bits; Python integers remain exact.
    coefficient = 1
    for count in range(1, balls + 1):
        coefficient = coefficient * (boxes + count) // count
    answer *= coefficient
stdout.write(str(answer))

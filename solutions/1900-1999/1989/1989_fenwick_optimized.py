from array import array
from sys import stdin, stdout


MOD = 1_000_000_007
BASE = 131
ALPHABET_SIZE = 256
OUTPUT_BATCH = 8192
SMALL_QUERY = 3
DECIMAL = 10
SPACE = ord(" ")
ZERO = ord("0")
NINE = ord("9")
CHANGE = ord("c")


def main():
    read = stdin.buffer.readline
    word = bytearray(read().strip())
    size = len(word)
    query_count = int(read())
    commands = stdin.buffer.read()
    cursor = 0
    reverse = word[::-1]
    powers = array("I", [1]) * size
    for i in range(1, size):
        powers[i] = powers[i - 1] * BASE % MOD

    # Each Fenwick node stores both weighted sums for its interval.
    forward = array("I", [0]) * (size + 1)
    backward = array("I", [0]) * (size + 1)
    counts = [0] * ALPHABET_SIZE
    for i, value in enumerate(word):
        forward[i + 1] = value * powers[i] % MOD
        backward[i + 1] = value * powers[size - 1 - i] % MOD
        counts[value] += 1
    for i in range(1, size + 1):
        parent = i + (i & -i)
        if parent <= size:
            forward[parent] = (forward[parent] + forward[i]) % MOD
            backward[parent] = (backward[parent] + backward[i]) % MOD
    types = sum(count > 0 for count in counts)

    # PyPy can trace this byte parser without allocating split tokens.
    def number():
        nonlocal cursor
        while commands[cursor] <= SPACE:
            cursor += 1
        value = 0
        while cursor < len(commands) and ZERO <= commands[cursor] <= NINE:
            value = value * DECIMAL + commands[cursor] - ZERO
            cursor += 1
        return value

    def prefix(index):
        a = b = 0
        while index:
            a += forward[index]
            b += backward[index]
            index &= index - 1
        return a, b

    left = right = mismatches = 0
    output = []
    append = output.append
    write = stdout.buffer.write
    for _ in range(query_count):
        while commands[cursor] <= SPACE:
            cursor += 1
        operation = commands[cursor]
        while commands[cursor] > SPACE:
            cursor += 1
        first = number() - 1
        if operation == CHANGE:
            while commands[cursor] <= SPACE:
                cursor += 1
            value = commands[cursor]
            cursor += 1
            old = word[first]
            if old == value:
                continue
            # Maintain the exact mismatch count for the last proven palindrome.
            if left <= first < right:
                mirror = left + right - 1 - first
                if mirror != first:
                    mismatches += (word[mirror] != value) - (word[mirror] != old)
            word[first] = value
            reverse[size - 1 - first] = value
            counts[old] -= 1
            if counts[old] == 0:
                types -= 1
            if counts[value] == 0:
                types += 1
            counts[value] += 1
            difference = value - old
            delta = difference * powers[first]
            delta_reverse = difference * powers[size - 1 - first]
            index = first + 1
            while index <= size:
                forward[index] = (forward[index] + delta) % MOD
                backward[index] = (backward[index] + delta_reverse) % MOD
                index += index & -index
            continue

        end = number()
        if types == 1:
            palindrome = True
        elif first == left and end == right:
            palindrome = mismatches == 0
        elif mismatches == 0 and first >= left and first + end == left + right:
            # A centered subinterval of a palindrome is itself a palindrome.
            palindrome = True
        elif word[first] != word[end - 1]:
            palindrome = False
        elif end - first <= SMALL_QUERY:
            palindrome = True
        else:
            a, b = prefix(end)
            c, d = prefix(first)
            # Shift both polynomial intervals to the same exponent range.
            palindrome = (a - c) * powers[size - end] % MOD == (b - d) * powers[first] % MOD
            if palindrome:
                # The sums can only reject. Verify every mirrored pair before saving a proof.
                half = (end - first) // 2
                start = size - end
                palindrome = word[first : first + half] == reverse[start : start + half]
                if palindrome:
                    left, right, mismatches = first, end, 0
        append(b"Yes" if palindrome else b"No")
        if len(output) == OUTPUT_BATCH:
            write(b"\n".join(output) + b"\n")
            output.clear()
    if output:
        write(b"\n".join(output) + b"\n")


main()

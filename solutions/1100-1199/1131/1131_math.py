def main():
    n, k = map(int, input().split())
    # Double the working count below min(n, k); it may overshoot n.
    # If computers remain, at most k receive a copy per later hour.
    have, hours = 1, 0
    while have < n and have < k:
        have *= 2
        hours += 1
    if have < n:
        hours += -(-(n - have) // k)
    print(hours)


main()

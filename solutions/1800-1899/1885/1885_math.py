def main():
    h, t, v, x = map(int, input().split())
    # For the minimum, use speed x or less and cover any deficit at v.
    # If h > t*x, speed h/t counts for all t seconds. Otherwise h/x is
    # only a supremum, approached as the speed tends to x from above.
    least = max(0, h - t * x) / (v - x)
    most = min(t, h / x)
    print("%.6f %.6f" % (least, most))


main()

import sys
from collections import Counter


def main():
    words = sys.stdin.read().split()
    n = int(words[0])
    largest = max(Counter(words[2::2]).values())
    # Let k = ceil(log2 c) for the largest prefecture; at least k rounds are unsafe.
    # Deal prefecture-sorted wrestlers into 2^k equal bracket blocks.
    # Each block has distinct prefectures, so its first n-k rounds are safe.
    unsafe = 0
    while 1 << unsafe < largest:
        unsafe += 1
    print(n - unsafe)


main()

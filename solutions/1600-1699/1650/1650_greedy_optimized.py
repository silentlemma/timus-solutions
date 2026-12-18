from heapq import heapify, heappop, heappush
from os import _exit, write
import sys

CITY_BITS = 16
CITY_MASK = (1 << CITY_BITS) - 1
REBUILD_FACTOR = 3
REBUILD_MARGIN = 1024


def packed_key(total, city):
    # At most n+k<=60000 cities: the low sixteen bits identify the city.
    return (-total << CITY_BITS) + city


def main():
    source = sys.stdin.buffer
    n = int(source.readline())
    ids, people, totals = {}, {}, []
    for _ in range(n):
        who, name, wealth = source.readline().split()
        if name not in ids:
            ids[name] = len(totals)
            totals.append(0)
        city, wealth = ids[name], int(wealth)
        people[who] = [city, wealth]
        totals[city] += wealth
    last_day, trips = map(int, source.readline().split())
    days = [0] * len(totals)
    frequency = {}
    for value in totals:
        frequency[value] = frequency.get(value, 0) + 1
    heap = [packed_key(value, city) for city, value in enumerate(totals)]
    heapify(heap)
    push, pop = heappush, heappop

    def change(city, old, value):
        # Only positive totals can lead. Avoid counting or pushing empty cities.
        if old:
            remaining = frequency[old] - 1
            if remaining:
                frequency[old] = remaining
            else:
                del frequency[old]
        totals[city] = value
        if value:
            frequency[value] = frequency.get(value, 0) + 1
            push(heap, (-value << CITY_BITS) + city)

    def credit(length):
        if length == 0:
            return
        while True:
            key = heap[0]
            city, value = key & CITY_MASK, -(key >> CITY_BITS)
            if value == totals[city]:
                break
            pop(heap)
        # Count cities, not valid duplicate heap entries after a return trip.
        if frequency[value] == 1:
            days[city] += length

    today = 1
    for _ in range(trips):
        day, who, name = source.readline().split()
        day = int(day)
        if day >= today:
            credit(day + 1 - today)
            today = day + 1
        target = ids.get(name)
        if target is None:
            target = ids[name] = len(totals)
            totals.append(0)
            days.append(0)
        person = people[who]
        origin, wealth = person
        if target != origin:
            old = totals[origin]
            change(origin, old, old - wealth)
            old = totals[target]
            change(target, old, old + wealth)
            person[0] = target
        # Rebuild only after enough stale keys accumulate to pay for a linear scan.
        if len(heap) > REBUILD_FACTOR * len(totals) + REBUILD_MARGIN:
            heap = [packed_key(value, city) for city, value in enumerate(totals) if value]
            heapify(heap)
    credit(last_day + 1 - today)
    # Only cities with credited days need to take part in the final sort.
    leaders = sorted(name for name, city in ids.items() if days[city])
    answer = b"".join(name + b" " + str(days[ids[name]]).encode() + b"\n" for name in leaders)
    # Complete every raw write before bypassing buffered interpreter shutdown.
    view = memoryview(answer)
    offset = 0
    while offset < len(view):
        offset += write(1, view[offset:])
    _exit(0)


main()

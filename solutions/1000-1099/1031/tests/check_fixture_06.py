"""Independently certify the expected shortest-path cost of stored fixture 06."""

import argparse
import hashlib
import heapq
import json
from pathlib import Path


def certificate():
    input_path = Path(__file__).with_name("06.in")
    expected_path = Path(__file__).with_name("06.out")
    values = list(map(int, input_path.read_text().split()))
    lengths, prices = values[:3], values[3:6]
    count, start, finish = values[6:9]
    positions = [0, 0] + values[9:]
    assert len(positions) == count + 1
    graph = [[] for _ in range(count + 1)]
    edges = []
    for left in range(1, count + 1):
        for right in range(left + 1, count + 1):
            distance = positions[right] - positions[left]
            fares = [price for limit, price in zip(lengths, prices) if distance <= limit]
            if fares:
                fee = min(fares)
                graph[left].append((right, fee))
                graph[right].append((left, fee))
                edges.append((left, right, fee))

    # This full undirected graph search does not use either station DP.
    labels = [float("inf")] * (count + 1)
    labels[start] = 0
    parent = {}
    queue = [(0, start)]
    while queue:
        cost, vertex = heapq.heappop(queue)
        if cost != labels[vertex]:
            continue
        for other, fee in graph[vertex]:
            candidate = cost + fee
            if candidate < labels[other]:
                labels[other] = candidate
                parent[other] = (vertex, fee)
                heapq.heappush(queue, (candidate, other))

    expected = int(expected_path.read_text().strip())
    assert labels[finish] == expected
    # Edge inequalities telescope to a lower bound for every possible route.
    assert labels[start] == 0
    assert all(abs(labels[left] - labels[right]) <= fee for left, right, fee in edges)
    route = [finish]
    total = 0
    vertex = finish
    while vertex != start:
        vertex, fee = parent[vertex]
        total += fee
        route.append(vertex)
    route.reverse()
    # This concrete route attains the lower bound, independently certifying it.
    assert total == expected
    return {
        "fixture": "06",
        "input_sha256": hashlib.sha256(input_path.read_bytes()).hexdigest(),
        "expected_sha256": hashlib.sha256(expected_path.read_bytes()).hexdigest(),
        "station_count": count,
        "undirected_edges": len(edges),
        "oriented_edge_inequalities_checked": 2 * len(edges),
        "start": start,
        "finish": finish,
        "expected": expected,
        "computed_optimum": labels[finish],
        "route_fee_sum": total,
        "all_edge_label_inequalities_pass": True,
        "distance_labels": labels[1:],
        "route_stations": route,
        "method": "Full undirected legal-ticket graph and heap Dijkstra, followed by all-edge lower-bound and matching-route checks.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the stored certificate")
    args = parser.parse_args()
    result = certificate()
    path = Path(__file__).with_name("06.certificate.json")
    if args.write:
        path.write_text(json.dumps(result, allow_nan=False) + "\n", encoding="utf-8", newline="\n")
    else:
        assert json.loads(path.read_text()) == result
    print(json.dumps(result, allow_nan=False))


if __name__ == "__main__":
    main()

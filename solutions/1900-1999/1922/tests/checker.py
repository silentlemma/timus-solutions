"""Validate all reliable nonempty teams, ignoring team and member order."""

from pathlib import Path
import sys


def expected_teams(values):
    count = len(values)
    frequency = [0] * (max(max(values), count + 1) + 1)
    for value in values:
        frequency[value] += 1
    eligible = 0
    teams = set()
    for size in range(1, count + 1):
        eligible += frequency[size]
        if eligible == size and frequency[size + 1] == 0:
            teams.add(frozenset(index + 1 for index, value in enumerate(values) if value <= size))
    return teams


def check(values, output):
    count = len(values)
    lines = output.splitlines()
    if not lines or len(lines[0].split()) != 1:
        return False, "expected the team count on its own line"

    def parse(token):
        digits = token[1:] if token.startswith("+") else token
        if not digits.isascii() or not digits.isdecimal():
            return -1
        digits = digits.lstrip("0") or "0"
        return int(digits) if len(digits) <= len(str(count)) else -1

    total = parse(lines[0].strip())
    if not 0 <= total <= count or len(lines) != total + 1:
        return False, "expected one line per team"
    emitted = set()
    for line in lines[1:]:
        fields = line.split()
        if not fields:
            return False, "missing team size"
        size = parse(fields[0])
        if not 1 <= size <= count or len(fields) != size + 1:
            return False, "invalid nonempty team size"
        members = [parse(token) for token in fields[1:]]
        if any(not 1 <= member <= count for member in members):
            return False, "member index outside input"
        team = frozenset(members)
        if len(team) != size:
            return False, "duplicate member"
        if team in emitted:
            return False, "duplicate team"
        if any(values[member - 1] > size for member in team):
            return False, "team is not effective"
        if any(index + 1 not in team and value <= size + 1 for index, value in enumerate(values)):
            return False, "one outsider can be added effectively"
        emitted.add(team)
    return emitted == expected_teams(values), "the complete set of reliable teams is required"


if __name__ == "__main__":
    data = list(map(int, Path(sys.argv[1]).read_text().split()))
    accepted, reason = check(data[1 : data[0] + 1], Path(sys.argv[3]).read_text())
    print(reason)
    sys.exit(0 if accepted else 1)

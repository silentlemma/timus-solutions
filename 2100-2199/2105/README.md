# 2105. Meetings of two riders going opposite ways

[Timus 2105](https://acm.timus.ru/problem.aspx?space=1&num=2105) · difficulty 206 · math

Original problem by Nikita Sivukhin, from the Ural FU Junior Championship 2016.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Two kids ride around a circular path of length L in opposite directions
with speeds v_A and v_B, starting together, for T seconds; sometimes one
of them stops for a while. A meeting is a moment when they are at the
same point after not being there just before. Count the meetings. The
limits are 1 second and 64 MB.

## Input

The first line gives four integers L, T, v_A, v_B with 1 ≤ L ≤ 10⁹, 1 ≤ T ≤ 10⁶ and 1 ≤ v_A, v_B ≤ 1000. The next line gives 0 ≤ n ≤ 10⁵. Each of the next n lines gives three integers, the rider (1 for v_A, 2 for v_B), start time and duration. Both times are nonnegative and their sum is at most T. Stops are sorted by nondecreasing start time. Two stops of the same rider intersect in at most one point. Stops may touch, have zero duration or coincide with the other rider's stops.

## Output

The number of meetings.

## Checking

The local checker normalizes line endings and ignores trailing whitespace. Leading spaces and extra tokens matter.

## Examples

### Example 1

Input:

```
8 9 3 1
4
1 1 2
1 3 2
2 4 1
1 9 0
```

Output:

```
2
```

## Solution

The combined distance is continuous and never decreases. Because the riders travel in opposite directions, they coincide exactly at multiples of L. Count the first arrival at each positive multiple, including one reached at T. A pause at the same spot adds no meeting, and the start is excluded.

Add each rider's stop durations. Touching endpoints add no time and zero-duration stops contribute nothing. With totals A and B the answer is ⌊(v_A(T−A) + v_B(T−B)) / L⌋. In the example the total distance is 3·5 + 1·8 = 23, enough for two meetings.

The distance is at most 2·10⁹.

## Language notes

For I bytes, time is O(I+n+1). C++, Go and Java stream the records with constant working space. Rust retains the input, Python also stores parsed values. Rust has no eligible competitors in the audited cohort. Its acceptance relies on a manual algorithm review with no numerical rank.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2105_math.cpp](2105_math.cpp) | G++ 13.2 x64 | math | O(I+n+1) time; O(1) space | AC | 0.015 s | 136 KB | 11294747 |
| [2105_math.go](2105_math.go) | Go 1.14 x64 | math | O(I+n+1) time; O(1) space | AC | 0.015 s | 1084 KB | 11294750 |
| [2105_math.java](2105_math.java) | Java 1.8 | math | O(I+n+1) time; O(1) space | AC | 0.093 s | 388 KB | 11309241 |
| [2105_math.py](2105_math.py) | Python 3.12 x64 | math | O(I+n+1) time; O(I+n) space | AC | 0.062 s | 440 KB | 11294751 |
| [2105_math.rs](2105_math.rs) | Rust 1.75 x64 | math | O(I+n+1) time; O(I) space | AC | 0.015 s | 196 KB | 11309404 |

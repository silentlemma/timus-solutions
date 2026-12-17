# 2078. Bowling score bounds from frame totals

[Timus 2078](https://acm.timus.ru/problem.aspx?space=1&num=2078) · difficulty 275 · dp, simulation

Original problem by Alexander Krasnoselskikh, prepared by Oleg Dolgorukov.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Each pin knocked down scores one point. In each of frames 1–9 the player must roll twice unless the first roll clears all ten pins. A strike clears them in one roll and adds the next two rolls as a bonus. A spare clears them in two rolls and adds the next roll. In frame 10 the player must use both rolls and a third if the original rack is cleared in one or two rolls. Replace all ten pins whenever the rack is cleared and rolls remain. No further rolls or bonuses are awarded. Given only the ten frame totals, find the minimum and maximum possible scores. Time limit 2 seconds, memory limit 256 MB.

## Input

One line contains ten space-separated integers. The first nine frame totals range from 0 to 10 and the last from 0 to 30.

## Output

The least and the greatest score.

## Checking

The local exact comparator removes trailing whitespace from the COMPLETE actual and expected outputs with rstrip(), then compares them exactly. It does not tokenize integers: leading whitespace, extra internal spaces, tabs or a line break between the two answers remain significant. Print the least score, one space, then the greatest score.

## Examples

### Example 1

Input:

```
0 0 0 0 0 0 0 0 10 17
```

Output:

```
27 44
```

### Example 2

Input:

```
0 0 0 0 0 0 0 10 10 25
```

Output:

```
55 85
```

## Solution

The pins themselves give the same sum for every way to split the frames
into rolls; only the bonuses differ, and they look at most two rolls
ahead. So a DP runs from the last frame to the first, keeping for every
pair (x, y) of the first two rolls from the current frame on the least
and the greatest score of the frames from there to the end.

For the last frame every valid roll sequence with the right total is
tried: two rolls without a strike or spare, otherwise a third roll
on fresh pins (or on the rest of the pins after a strike and a partial
second roll). Its pair is its first two rolls, and its score is its
total.

A frame with fewer than 10 pins can be split as (r, t − r) for any r,
and its pair is exactly those two rolls. A frame with 10 pins is either
a strike, whose pair is (10, x) for the next frame's pair (x, y) and
whose bonus is x + y, or a spare (r, 10 − r) with bonus x. The answer is
the extreme over the pairs of the first frame; there are at most 121
pairs, so the work is O(1).

In own example 1 the first eight frames are empty. Frame 9 as spare(0,10) and last(0,10,7) give 27; frame 9 as strike(10) and last(10,7,0) give 44. In own example 2 the first seven are empty and the last frame totals 25, forcing its first two rolls to 10,10. Spares(0,10),(0,10) in frames 8,9 give 55; two strikes give 85. These are the minimum and maximum values, not just two possible scores.

## Optimized solutions

Keep the readable backward DP. The chronological dp_simulation variants track pending bonuses for the next two rolls: only (0,0),(1,0),(1,1),(2,1) are reachable. Store minimum and maximum score for each. For an open/spare two-roll frame of total t, extra score is b*t+(a-b)*first; since a>=b, its extrema occur at the allowed endpoints for the first roll. A strike consumes the old first bonus, shifts the second and adds its own next-two-roll bonuses. In the last frame no new bonuses are created; rack-reset rules give the allowed extrema, including totals above 20 forcing the first two rolls to be 10. These transitions cover every legal roll sequence. Four score states replace 121 future-roll pairs: O(F) time and constant score storage. Different input/output representations have their own Accepted receipts.

## Language notes

C++ keeps the backward DP. Go, Java, Python and Rust also implement the four-state forward DP. Go used less memory at the same time. Java and Rust reduced both measures. Python ran faster but used more memory. Both Python entries use CPython. Differences of one clock tick may vary across runs.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2078_dp.cpp](2078_dp.cpp) | G++ 13.2 x64 | dp | O(1) | AC | 0.015 s | 116 KB | 11342427 |
| [2078_dp.go](2078_dp.go) | Go 1.14 x64 | dp | O(1) | AC | 0.031 s | 1144 KB | 11294529 |
| [2078_dp.java](2078_dp.java) | Java 1.8 | dp | O(1) | AC | 0.125 s | 1660 KB | 11309236 |
| [2078_dp.py](2078_dp.py) | Python 3.12 x64 | dp | O(1) | AC | 0.093 s | 708 KB | 11294532 |
| [2078_dp.rs](2078_dp.rs) | Rust 1.75 x64 | dp | O(1) | AC | 0.031 s | 224 KB | 11309237 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2078_dp_simulation_optimized.go](2078_dp_simulation_optimized.go) | Go 1.14 x64 | dp, simulation | O(F) time; O(1) score state | AC | 0.031 s | 324 KB | 11342592 |
| [2078_dp_simulation_optimized.java](2078_dp_simulation_optimized.java) | Java 1.8 | dp, simulation | O(F) time; O(1) score state | AC | 0.109 s | 376 KB | 11342682 |
| [2078_dp_simulation_optimized.py](2078_dp_simulation_optimized.py) | Python 3.12 x64 | dp, simulation | O(F) time; O(1) score state plus O(F) input | AC | 0.078 s | 808 KB | 11342441 |
| [2078_dp_simulation_optimized.rs](2078_dp_simulation_optimized.rs) | Rust 1.75 x64 | dp, simulation | O(F) time; O(1) score state | AC | 0.015 s | 60 KB | 11342698 |

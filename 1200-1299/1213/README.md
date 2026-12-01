# 1213. Fewest partitions to drive the cockroaches into the airlock

[Timus 1213](https://acm.timus.ru/problem.aspx?space=1&num=1213) · difficulty 170 · graphs

Original problem by Evgeny Krokhalev, from the USU Open Collegiate Programming Contest, October 2002, Junior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A cargo module has up to 30 compartments joined by partitions, and every
compartment is full of cockroaches. Filling a compartment with gas and
opening one of its partitions drives all its cockroaches into the
neighbouring compartment. Every compartment is connected to the airlock.
Find the fewest partition openings that gather all the cockroaches in the
airlock.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The name of the airlock, then one partition per line as two compartment
names joined by `-`, then a line `#`. Names are up to 20 Latin letters
and digits, and letter case matters.

## Output

The fewest openings.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
Dock
Dock-A1
A1-a1
a1-B2
Dock-B2
#
```

Output:

```
3
```

## Solution

Every compartment other than the airlock starts with cockroaches and must
end empty, and a compartment only empties when one of its own partitions
is opened, so at least one opening per compartment is needed. That many
is also enough: take a tree of partitions that reaches the airlock from
every compartment and empty the compartments from the farthest towards
the airlock, each through its partition on the way. The answer is the
number of different compartment names minus one.

Let P be the number of partition records, U≤30 the number of distinct names, A≤20 the maximum name length, I the input bytes and H the largest input line. Simple C++ uses an ordered `std::set`: `O(I + P A log(U+1))` time and `O(U A)` stored names plus I/O buffers. Go/Java/Python/Rust use hash collections: expected `O(I + P A)` time; hash operations are not a common comparison-tree `O(P log P)` algorithm. Simple Python retains all split input tokens and Rust retains the entire input String, giving `O(I + U A)` storage; streaming Go/Java keep `O(U A)` names plus reader buffers/current tokens. Optimized Java and Python retain only the current line/tokens and names, `O(U A + H + B)` space with library buffer B. Optimized C++ and Rust search names linearly: worst-case `O(I + P U A)` time. C++ actually reserves a fixed 30×21-byte name table and a 42-byte token buffer; optimized Rust uses `O(U A + H + B)` space. Under the fixed bounds on U and A these are linear in input length, but their data structures and stored input differ.

Pitfalls:

- `Engine` and `engine` are different compartments;
- the airlock may have no partitions listed at all, and then the answer
  is 0;
- the layout of the partitions does not matter, only how many
  compartments there are.

The answers were compared with a separately written solution on 100
random modules.

## Optimized solutions

`1213_graphs_optimized.py` reads partitions line by line into a hash set, rather than retaining all input tokens. It keeps the same U−1 counting proof. Flush the result before direct PyPy exit. Its time/space accounting is given above.

Compared with `1213_graphs.py`: time 0.078 s → 0.125 s; memory 384 KB → 268 KB.

The optimized C++ solution reads the partitions with `scanf` into a
buffer of 42 bytes, enough for two names of at most 20 characters and
the dash, and keeps the different names in a static table of 30 names of
21 bytes, searched with `strcmp`: there are at most 30 compartments, so
the linear search is cheap. This replaces `iostream`, `std::string` and
the nodes of `std::set`: {1213_graphs_optimized.cpp}.

The optimized Java solution reads the tokens with `BufferedReader` and
`StringTokenizer` instead of `Scanner`, whose regular expressions are
costly to set up. It finds the dash with `indexOf` and adds the two
names directly, without the temporary array and list wrapper made by
`split` and `Arrays.asList`: {1213_graphs_optimized.java}.

The optimized Rust solution reads the input line by line instead of
reading all of it into one string, and keeps the different names in a
small vector searched linearly instead of a hash set: there are at most
30 compartments, so at most 30 names are kept, whatever the number of
partitions: {1213_graphs_optimized.rs}.

### Measured gains

These are historical differences between paired Accepted measurements, not a universal 30%-improvement admission rule. All meaningful simple sources remain. Negative reduction means increased cost; an isolated timing tick is not a speed guarantee.

- `1213_graphs_optimized.cpp`: time reduction +0.00%; memory reduction
  +74.49%; base: `1213_graphs.cpp`.

- `1213_graphs_optimized.java`: time reduction +28.44%; memory reduction
  +72.07%; base: `1213_graphs.java`.

- `1213_graphs_optimized.rs`: time reduction +50.00%; memory reduction
  +50.96%; base: `1213_graphs.rs`.

## Language notes

Apply the shared [rating criteria](../../RATING_CRITERIA.md) and cached exact-source evidence. Both C++, simple Go, optimized Java, simple CPython and both Rust sources qualify. Simple Java remains unstarred teaching; the distinct PyPy alternative at 0.125 s / 268 KB misses its time target and retains its marker, while simple CPython at 0.078 s / 384 KB supplies Python fast coverage. Below 1024 KB compare time only; Go at 1064 KB needs both metrics and its one-rival exact-compiler reference comparison. Rust uses the same-language fallback. Memory savings alone do not admit the PyPy alternative.

All implementations count distinct case-sensitive names including the airlock and print U−1. Simple C++ uses an ordered set; Go/Java/Python/Rust use hashing. Optimized C++ and Rust use linear name lookup, while optimized Java/Python retain hashing. None stores the graph, although the correctness proof uses a spanning tree.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1213_graphs.cpp](1213_graphs.cpp) | G++ 13.2 x64 | graphs | O(I + P A log(U+1)) time; O(U A) space | AC | 0.015 s | 392 KB | 11283651 |
| [1213_graphs.go](1213_graphs.go) | Go 1.14 x64 | graphs | O(I + P A) expected time; O(U A + B) space | AC | 0.015 s | 1064 KB | 11283652 |
| [1213_graphs.java](1213_graphs.java) | Java 1.8 | graphs | O(I + P A) expected time; O(U A + B) space | AC | 0.109 s | 1876 KB | 11283654 |
| [1213_graphs.py](1213_graphs.py) | Python 3.12 x64 | graphs | O(I + P A) expected time; O(I + U A) space | AC | 0.078 s | 384 KB | 11283653 |
| [1213_graphs.rs](1213_graphs.rs) | Rust 1.75 x64 | graphs | O(I + P A) expected time; O(I + U A) space | AC | 0.062 s | 416 KB | 11283655 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1213_graphs_optimized.cpp](1213_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(I + P U A) time; fixed name table | AC | 0.015 s | 100 KB | 11307251 |
| [1213_graphs_optimized.java](1213_graphs_optimized.java) | Java 1.8 | graphs | O(I + P A) expected time; O(U A + H + B) space | AC | 0.078 s | 524 KB | 11307254 |
| [1213_graphs_optimized.rs](1213_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(I + P U A) time; O(U A + H + B) space | AC | 0.031 s | 204 KB | 11307256 |
| [1213_graphs_optimized.py](1213_graphs_optimized.py) \* | PyPy 3.10 x64 | graphs | O(I + P A) expected time; O(U A + H + B) space | AC | 0.125 s | 268 KB | 11325706 |

\* Accepted; the rating target is not yet met. This version may be optimized further.

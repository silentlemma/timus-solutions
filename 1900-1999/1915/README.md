# 1915. Titan Ruins: Reconstruction of Bygones

[Timus 1915](https://acm.timus.ru/problem.aspx?space=1&num=1915) · difficulty 228 · simulation

Original problem by Denis Dublennykh, from NEERC 2012, Eastern subregional contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Start with an empty stack. A positive operation pushes a value; −1 removes
and reports the top value; 0 puts a complete copy of the current stack
above it, preserving bottom-to-top order. Report all removed values.
Every removal is guaranteed to find a nonempty stack. The physical stack
may become exponentially larger than the operation count.
Limits: 2 seconds, 128 MB.

## Input

n, 1≤n≤1 000 000, followed by n lines, each containing one integer x.
It is either −1, 0, or a coin value in [1,1 000 000 000].

## Output

One removed value per line, in chronological order. If there are no
removals, the output is empty.

## Checking

Compare the integer output tokens exactly, including their order.

## Examples

```
10
2
5
0
-1
7
0
-1
-1
-1
9
```

```
5
7
2
5
```

## Solution

Read the operation list and count its P removals. At each step let r be
the number of removals still to come. Retain only the top min(h,r) values,
where h is the true, possibly enormous stack height. No later operation
can expose a deeper value without spending more than r removals.
If P=0 there is nothing to output. Once r reaches zero, later operations
are irrelevant.

Store the retained stack in a circular array of fixed capacity P, with
logical bottom b and stored size s. Positions wrap modulo P. Its logical
capacity is the shrinking r, which can be smaller than the physical P.

A push appends its value. If s=r, discard the stored bottom first, then
append at the new logical end. A removal reports the last stored element
and decrements both s and r.

For duplication, keep the existing top untouched. If s=r, it already
contains every future-observable value, so do nothing. Otherwise the
whole true stack is currently known and has size s. The copy adds below
the retained top at most q=min(s,r−s) values: exactly the last q values
of the old stack. Prepend that suffix in the circular array. The new
bottom is (b−q) mod P; the copied suffix begins at (b+s−q) mod P.
The destination occupies unused array positions and cannot overwrite
the source. A zero-size stack or a full logical capacity gives q=0.

### Correctness

Maintain that the stored sequence is precisely the last min(h,r) values
of the true stack. A push needs only the old top r−1 values and the new
value, so dropping the old bottom when full is valid. A removal changes
the desired depth to min(h−1,r−1), exactly the previous stored depth
minus one, and therefore reports the true top. During duplication, if
h≥r the desired top r values do not change. If h<r, the true stack is
fully stored; its doubled sequence ends with the old stack, preceded
by exactly the suffix described above. Thus every operation preserves
the invariant and every printed value is correct.

### Amortized bound

Each removal decreases s by one. An ordinary push increases it by one;
a full push has net zero effect. A duplication increases it by its copied
suffix length q. Initially s=0, and after the last removal r=s=0.
Consequently the total number of copied values equals P minus the number
of size-increasing pushes, and is at most P. Copy storms therefore do
not cause repeated large work. Time is `O(n)` and memory is `O(n)`:
the operation list and fixed ring each use at most n entries.

In the own example, copying [2,5] makes [2,5,2,5], then removal reports 5. Push 7 and duplicate; the next three removals report 7,2,5. After the first removal the observable capacity is 3 rather than the physical 4, so the full push must move the logical bottom and append at the logical end. The final push 9 is irrelevant.

Duplication preserves order: it does not reverse the stack. Prepend a
suffix below the retained top, never append a prefix above it. The logical
capacity shrinks only on removal. When r<P, a full push must drop the
bottom and append at the logical end, rather than simply overwrite the
old bottom slot. Handle copying an empty stack and an experiment without
output. Do not materialize exponential copies or shift a full array.

## Optimized solutions

All variants use the same shrinking ring and amortized bound. C++/Go/Java/Rust bases collect a complete P-value answer; their alternatives write each popped value through bounded output buffers instead. C++ keeps remainder operations for ring indices and uses fixed 4096-byte C input/output. Go also retains those remainders, replacing full ReadAll input by streaming ReadByte conversion. Java keeps the same buffered byte reader and remainder arithmetic; its key change is removing the answer array. Rust replaces complete input String and answer Vec by 4096-byte streaming input and buffered output, while keeping remainder indexing.

Python differs: the base ALREADY emits blocks of 8192 values using a generator and packed array('i') for operations/ring. Its alternative keeps block output but uses ordinary lists, direct file-descriptor I/O, and conditional wrap on hot ring accesses. Conditional wrapping in the copy loops also exists in the other simple sources; it is not a new optimization shared by every alternative. Python's measured memory increase and Rust's measured time increase below remain explicit tradeoffs.

- `1915_simulation_optimized.cpp`: 0.062 s / 7492 KB; base `1915_simulation.cpp`: 0.187 s / 11640 KB; relative change: time -66.8%, memory -35.6%.
- `1915_simulation_optimized.go`: 0.078 s / 9548 KB; base `1915_simulation.go`: 0.093 s / 21804 KB; relative change: time -16.1%, memory -56.2%.
- `1915_simulation_optimized.java`: 0.250 s / 8448 KB; base `1915_simulation.java`: 0.390 s / 12292 KB; relative change: time -35.9%, memory -31.3%.
- `1915_simulation_optimized.py`: 0.359 s / 37668 KB; base `1915_simulation.py`: 0.515 s / 16716 KB; relative change: time -30.3%, memory +125.3%.
- `1915_simulation_optimized.rs`: 0.062 s / 7856 KB; base `1915_simulation.rs`: 0.046 s / 16904 KB; relative change: time +34.8%, memory -53.5%.

## Language notes

With L input bytes, every implementation takes O(L+n+P)=O(L+n) time; the sum of copied suffix lengths up to the last removal is at most P. All keep n operations plus at most P ring entries, giving O(n+P) working space. C++/Go/Java/Rust bases additionally store P answers; base Go/Rust retain the complete input, giving O(L+n+P) total space. Other ports stream input. Python base uses packed signed32-bit arrays, its alternative Python lists: the same asymptotic bound has different object overhead. Both use bounded8192-value output blocks, not complete answers. Coin values≤10⁹ and ring arithmetic≤2P≤2·10⁶ fit signed32-bit types. P=0 returns before ring modulo; valid removals prevent underflow. The circular copy writes only unused slots, so source/destination never overlap. Buffers are explicitly flushed where required. All ten judged sources, comments and Accepted pairs remain unchanged. Python additionally needs O(B) transient readline space, where B is the longest input line; B is constant for canonical bounded-width lines.

The [shared criteria](../../RATING_CRITERIA.md) apply top ten or top 15% to every family, with selected-reference comparison for 1–10 exact-compiler rivals and a judge-tick allowance. Exclude foreign times below 0.015 s; own memory strictly below 1024 KB excludes memory. All entries here exceed 1024 KB, so both metrics matter. No independent first-place target, 30% improvement waiver or automatic empty-sample rank is used. These are saved comparisons, not live rankings.

C++ has 45 current rivals: optimized ranks 4/46 time and 9/46 memory pass top ten; base 5/46 and 25/46 fails memory but is retained for teaching. Java has 35: base 10/36 and 3/36 passes, optimized 3/36 and 1/36 passes. Go has ONE exact Go 1.14 rival #9118309 at 0.593 s / 31644 KB, limits 0.68195 s / 36390.60 KB; base 0.093 s / 21804 KB and alternative 0.078 s / 9548 KB both pass. PyPy has THREE exact PyPy 3.10 rivals: selected THIRD #10993139 at 0.796 s / 48372 KB, limits 0.91540 s / 55627.80 KB; both 0.515 s / 16716 KB and 0.359 s / 37668 KB pass. Rust has no current rival and explicitly falls back to two old Rust 1.25 / 1.58 entries; both times 1/3, memory 2/3 base and 1/3 alternative pass ordinary top ten. Small exact-cohort descriptive ranks do not replace reference tests; Rust fallback is not an exact Rust 1.75 sparse comparison. Preferred teaching files remain the simple source in each language; optimized C++ supplies its fast coverage.

Independent validation traces future output queries BACKWARDS through push/pop/copy operations and merges equal requested depths, rather than using the source ring. Small cases are also checked by a literal full-stack simulation; million-operation fixtures test copy storms, shrinking capacity, wrapped copies and output-block boundaries.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1915_simulation.cpp](1915_simulation.cpp) | G++ 13.2 x64 | simulation | O(L+n+P) time; O(n+P) space | AC | 0.187 s | 11640 KB | 11291421 |
| [1915_simulation.go](1915_simulation.go) | Go 1.14 x64 | simulation | O(L+n+P) time; O(L+n+P) space | AC | 0.093 s | 21804 KB | 11291424 |
| [1915_simulation.java](1915_simulation.java) | Java 1.8 | simulation | O(L+n+P) time; O(n+P) space | AC | 0.390 s | 12292 KB | 11309214 |
| [1915_simulation.py](1915_simulation.py) | PyPy 3.10 x64 | simulation | O(L+n+P) time; O(n+P+B) space | AC | 0.515 s | 16716 KB | 11291425 |
| [1915_simulation.rs](1915_simulation.rs) | Rust 1.75 x64 | simulation | O(L+n+P) time; O(L+n+P) space | AC | 0.046 s | 16904 KB | 11291432 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1915_simulation_optimized.cpp](1915_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(L+n+P) time; O(n+P) space | AC | 0.062 s | 7492 KB | 11308596 |
| [1915_simulation_optimized.go](1915_simulation_optimized.go) | Go 1.14 x64 | simulation | O(L+n+P) time; O(n+P) space | AC | 0.078 s | 9548 KB | 11308605 |
| [1915_simulation_optimized.java](1915_simulation_optimized.java) | Java 1.8 | simulation | O(L+n+P) time; O(n+P) space | AC | 0.250 s | 8448 KB | 11308601 |
| [1915_simulation_optimized.py](1915_simulation_optimized.py) | PyPy 3.10 x64 | simulation | O(L+n+P) time; O(n+P+B) space | AC | 0.359 s | 37668 KB | 11309401 |
| [1915_simulation_optimized.rs](1915_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(L+n+P) time; O(n+P) space | AC | 0.062 s | 7856 KB | 11308602 |

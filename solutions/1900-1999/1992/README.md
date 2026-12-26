# 1992. Share learning and undo histories

[Timus 1992](https://acm.timus.ru/problem.aspx?space=1&num=1992) · difficulty 372 · trees, simulation

Original problem by Egor Shchelkonogov.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Initially entity 1 has no learned programs and no undo history. Maintain
ordered learning histories under `n` commands, with program identifiers
from `1` through `m`. Learning appends a program and clears that
entity's undo history. Undo removes the last learned program and records
it; redo restores the most recently undone program. Copying creates a
new entity with both current sequences copied. Queries ask for the last
learned program, or `basic` when none is learned.

The bounds are `1≤n,m≤500000`. All commands are valid: referenced
entities already exist, a newly learned program is not currently learned
by that entity, undo has a program to remove, and redo has a record to
restore. A rolled-back program may be learned again. Time limit: 2
seconds; memory limit: 64 MB.

## Input

The first line contains n m. Each of the next n lines contains exactly one command:

- `learn c p`: learn program `p`, `1≤p≤m`, and clear the undo history of
  entity `c`.
- `rollback c`: undo its last learned program.
- `relearn c`: restore its most recent rollback.
- `clone c`: copy both histories into the next new entity.
- `check c`: query its last learned program.

New entity identifiers increase in creation order, starting after the
initial identifier 1. Copying does not change the source entity.

## Output

For every `check`, in order, print the program identifier or lowercase
`basic` on its own line. If there are no queries, the output is empty.

## Checking

Outputs are compared token by token.

## Examples

Input:

```
16 20
check 1
learn 1 4
learn 1 9
rollback 1
clone 1
relearn 2
learn 1 7
check 1
check 2
rollback 2
clone 2
relearn 3
rollback 1
check 1
check 3
check 2
```

Output:

```
basic
7
9
4
9
4
```

The own example first reports basic. Entity 1 learns 4 and 9, rolls back 9, and copies both histories to entity 2. Entity 2 restores 9, while learning 7 on entity 1 clears only its own undo history: checks report 7 and 9. Rolling back entity 2 and cloning it creates entity 3 with pending program 9, which entity 3 restores. Entity 1 independently rolls back 7; the last three checks report 4, 9 and 4 for entities 1, 3 and 2.

## Solution

Give each entity two stack heads: `A` for learned programs, most recent
first, and `R` for undone programs, most recent rollback first. All
stacks share one global pool. A node stores `(program, previous)` and is
immutable after creation; index 0 means an empty stack. To push `p` onto
head `h`, allocate a fresh node `(p,h)` and return its index. Popping
reads the node's `previous` index.

Commands act as follows:

- Learn: `A=push(p,A)`, `R=0`.
- Rollback: remember `t=A`, then `A=previous[t]`, `R=push(value[t],R)`.
- Relearn: remember `t=R`, then `R=previous[t]`, `A=push(value[t],A)`.
- Clone: copy the two integer head indices to the new entity.
- Check: print `value[A]` if `A` is nonzero, otherwise `basic`.

Clearing undo history only replaces its head with zero; do not erase
shared nodes. Old nodes may still be reachable from another entity. A
clone shares the underlying immutable tails, while future changes
replace only its own heads. No traversal, list copy or
program-membership set is needed; command validity is guaranteed.

For any nonzero head `h`, define its represented sequence as `value[h]`
followed by the sequence at `previous[h]`; head zero represents the
empty sequence. A new push has exactly the old sequence with its new
element on top. Since existing nodes never change, copying a head
preserves its complete sequence forever, regardless of later updates to
another head.

Induct on commands. Initially both heads represent empty histories.
Learn pushes the requested program and removes the redo sequence.
Rollback moves exactly the top learned program to redo; relearn performs
the inverse move. Clone preserves both represented sequences, and check
reads their correct learned top. Therefore the two represented stacks
always equal the specified histories and every printed answer is
correct.

Each learn, rollback or relearn creates one node; clone and check create
none. There are at most `n` nodes and `n+1` entities. Four arrays of
length `n+2` store values, predecessor indices and the two head tables.
All numbers fit 32 bits. At maximum size their element storage is
`4·4·(500000+2)=8000032` bytes, about 7.63 MiB.

Stack work per command is `O(1)`, total `O(n)` with bounded command
tokens; memory is `O(n)`. Let `I` be input bytes and `B` output bytes.
Go and Rust also retain `I`; C++, Go, Python and Rust buffer `B`. Java
streams output through a buffered writer, using a reusable digit array
instead of allocating a string per numeric answer. In these formats
`B≤7n`, so the total remains linear.

## Optimized solutions

The C++ alternative stores immutable stack nodes and entity head pairs in one arena. Nodes grow from the front and heads from the back. A command allocates at most one node or one entity, so n + 2 pairs suffice for both regions. Input uses a fixed 64 KiB refill buffer and parses command words and numbers directly. A separate 64 KiB output buffer formats integers directly and flushes complete blocks. The arena preserves the O(n) bound while reducing allocated storage relative to the basic arrays. The recorded arena implementation improves both time and memory over the basic C++ version.

## Language notes

Python uses compact integer arrays and reads one command line at a time. Basic Go uses 32-bit arrays and retains input bytes. Java combines integer arrays, buffered byte input and streaming output. Basic Rust stores 32-bit indices and retains input bytes. These four basic sources already meet the shared acceptance criteria, so no additional optimized copies are needed. The slower Go and Rust alternatives remain in the private archive. The readable basic C++ source remains available alongside the memory-saving arena candidate. The tables retain each Accepted time and memory pair together. Every required language needs a qualifying implementation, and each distinct optimized row must meet the applicable [rating criteria](../../../docs/RATING_CRITERIA.md). Readable Accepted basic versions may remain below the performance target.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1992_trees.cpp](1992_trees.cpp) | G++ 13.2 x64 | trees | O(n) | AC | 0.156 s | 13608 KB | 11292388 |
| [1992_trees.go](1992_trees.go) | Go 1.14 x64 | trees | O(n) | AC | 0.062 s | 32780 KB | 11292389 |
| [1992_trees.java](1992_trees.java) | Java 1.8 | trees | O(n) | AC | 0.187 s | 10684 KB | 11328329 |
| [1992_trees.py](1992_trees.py) | Python 3.12 x64 | trees | O(n) | AC | 0.609 s | 14972 KB | 11292390 |
| [1992_trees.rs](1992_trees.rs) | Rust 1.75 x64 | trees | O(n) | AC | 0.078 s | 13340 KB | 11292393 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1992_trees_optimized.cpp](1992_trees_optimized.cpp) | G++ 13.2 x64 | trees | O(n) | AC | 0.046 s | 3712 KB | 11345740 |

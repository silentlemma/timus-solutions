# 1067. A folder tree rebuilt from full paths

[Timus 1067](https://acm.timus.ru/problem.aspx?space=1&num=1067) · difficulty 357 · trees, sorting

Original problem from the ACM ICPC Northeastern European Regional Contest 2000–2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`N` different folder paths are given (`1 ≤ N ≤ 500`), each up to 80
characters long, with folder names separated by backslashes. A name has 1
to 8 characters: capital letters, digits and the special characters
``!#$%&'()-@^_`{}~``. Print the folder tree: every folder on its own line,
indented by one space per level, with the subfolders of each folder right
after it. Sort only siblings of the same parent lexicographically,
then print each sibling together with its entire subtree before the next.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

`N`, then `N` lines with the paths.

## Output

The tree, one folder per line.

## Checking

The output must be equal to the expected text; only trailing whitespace at
the very end is ignored. The leading spaces are part of the answer.

## Examples

### Example 1

Input:

```
5
BIN\TMP
DATA\LOG\JAN
BIN\DOC
BINARY
DATA\CFG
```

Output:

```
BIN
 DOC
 TMP
BINARY
DATA
 CFG
 LOG
  JAN
```

## Solution

Put every path into a tree of folders: walk from the root along the names
of the path, creating the folders that are missing. Then a depth-first walk
prints each folder with as many spaces as its depth, visiting the
subfolders in sorted order. With a sorted map in every folder the order
comes for free. `O(L log N)` for the total length `L` of the paths.

This is a worst-case bound for ordered maps. The basic Go and Python implementations use hash maps and sort sibling names, so their bound is expected. In the worst case collisions can force a scan of N siblings per lookup, giving O(LN + P) time including P bytes of output. The path length limit bounds the depth, so P is O(L).

Let D be maximum path depth and P the output byte length. The trie
stores O(L) name characters and nodes; DFS adds O(D) frames and sorting
keys within child groups uses at most O(L) references in total. C++/Java/
Python/Rust bases that accumulate the output also retain O(P) bytes;
Go streams through a bounded writer. Sorted-path alternatives store
O(L+N) path data and sorting workspace, then stream output; Python
additionally prepares the full input. Include input bytes separately
where retained, rather than treating indentation as free.

Pitfalls:

- sorting the full paths as strings is not enough: the backslash sits in
  the middle of the code table, after the capital letters and digits but
  before `^`, `_`, `` ` ``, `{`, `}` and `~`, so `A!` would come between
  `A` and `A\X`; the names have to be compared level by level;
- a folder in the middle of a path may never be listed on its own, and
  equal names under different parents are different folders;
- the paths contain no spaces, so they can be read as whitespace-separated
  tokens, which also ignores any carriage returns.

The answers were checked by sorting every prefix of every path as a tuple
of names: a folder then comes right before its whole subtree.

## Optimized solutions

C++ and Python sort paths by their sequences of directory names. C++ replaces each separator with a zero byte, which sorts before every legal name character. Python sorts tuples of byte strings. All paths sharing a directory prefix are consecutive, so print only the components beyond the prefix shared with the previous path. P is the number of output bytes, including indentation.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — same time, less memory.
- **Python** — same time, less memory.

## Language notes

These notes describe the simple implementations.

- C++, Java and Rust keep the subfolders in a sorted map (`std::map`,
  `TreeMap`, `BTreeMap`); Go and Python keep a hash map and sort its keys
  when printing.
- All languages compare the names by character codes, which is the order
  the problem expects for these characters.
- Java splits a path with the regular expression `\\`, a single escaped
  backslash.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1067_trees_sorting.cpp](1067_trees_sorting.cpp) | G++ 13.2 x64 | trees, sorting | O(L log N) | AC | 0.015 s | 3472 KB | 11278872 |
| [1067_trees_sorting.go](1067_trees_sorting.go) | Go 1.14 x64 | trees, sorting | O(L log N) expected; O(LN + P) worst | AC | 0.015 s | 8376 KB | 11278874 |
| [1067_trees_sorting.java](1067_trees_sorting.java) | Java 1.8 | trees, sorting | O(L log N) | AC | 0.093 s | 7380 KB | 11278879 |
| [1067_trees_sorting.py](1067_trees_sorting.py) | Python 3.12 x64 | trees, sorting | O(L log N) expected; O(LN + P) worst | AC | 0.078 s | 6692 KB | 11278877 |
| [1067_trees_sorting.rs](1067_trees_sorting.rs) | Rust 1.75 x64 | trees, sorting | O(L log N) | AC | 0.031 s | 12116 KB | 11278881 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1067_sorting_optimized.cpp](1067_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(L log N + P) | AC | 0.015 s | 484 KB | 11310423 |
| [1067_sorting_optimized.py](1067_sorting_optimized.py) | Python 3.12 x64 | sorting | O(L log N + P) | AC | 0.078 s | 740 KB | 11310426 |

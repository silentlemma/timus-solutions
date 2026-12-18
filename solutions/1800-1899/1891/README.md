# 1891. Language Ocean

[Timus 1891](https://acm.timus.ru/problem.aspx?space=1&num=1891) · difficulty 710 · parsing

Original problem by Alex Samsonov, from the NEERC 2011 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Type-check a sequence of variable declarations. The available types are
`int`, `real` and `string`. Each declaration initializes a new variable
with a function call; its declared type is either one of these types or
`auto`, which takes the function's return type.

Functions can share a name. A call selects a function by its name and
the ordered list of argument types, including the number of arguments.
Arguments must be variables declared on earlier lines. Types must match
exactly: there are no implicit conversions. Function and variable names
belong to separate namespaces, so they may coincide.

Find the first erroneous declaration. Within that line, check errors
in this priority order:

- `Double declaration`: the variable name has already been declared;
- `Unknown variable`: at least one argument is not yet declared;
- `No such function`: no function has the required name and argument types;
- `Invalid initialization`: an explicit declared type differs from the return type.

If the whole program is valid, list the inferred types of its `auto`
variables in declaration order. The limits are 1 second and 64 MB.

## Input

First comes f, the number of function headers, with 1 ≤ f ≤ 100.
Each of the next f lines has the form `name(type, ..., type) : type`;
the parameter list may be empty. Two headers never have both the same
name and the same ordered parameter types.

Then comes n, the number of declarations, with 1 ≤ n ≤ 100. Each of
the next n lines has the form `type variable = name(argument, ..., argument)`;
here `type` may also be `auto`, and arguments are variable names.
Every header and call has at most 10 arguments.

Names have 1 to 20 letters. Variable names contain only lowercase
English letters; function names may also contain uppercase English
letters and are case-sensitive. The words `int`, `real`, `string` and
`auto` cannot be names. Spacing follows the examples; the input has
valid syntax, so only the listed semantic errors need checking.

## Output

On an error, print `Error on line k: message`, using the declaration's
1-based line number and the exact error message above. Print no inferred
types in this case, even for earlier valid lines.

Otherwise print `name : type` for each `auto` variable in declaration
order. If there are no `auto` declarations, the output is empty.

## Checking

Outputs are compared token by token.

## Examples

### Example 1

Input:

```
3
Digit() : int
Promote(int) : real
Echo(real) : string
4
auto count = Digit()
real value = Promote(count)
auto label = Echo(value)
int saved = Digit()
```

Output:

```
count : int
label : string
```

### Example 2

Input:

```
1
Fresh() : string
2
auto item = Fresh()
int item = Missing(later)
```

Output:

```
Error on line 2: Double declaration
```

### Example 3

Input:

```
3
MakeInt() : int
MakeText() : string
Combine(string, int) : real
3
auto number = MakeInt()
auto text = MakeText()
real result = Combine(number, text)
```

Output:

```
Error on line 3: No such function
```

## Solution

Parse function headers into a map from a signature to a return type.
A signature consists of the function name and the ordered sequence
of parameter types; an empty sequence represents a parameterless
function. Keep another map from declared variable names to their types.
The punctuation separates fields and cannot occur inside a name.

Process declarations in order. First check whether the new variable
already exists. Only then look up every argument; any missing argument
produces `Unknown variable` before function resolution is attempted.
Use the argument types to construct the signature and look it up in the
function map. If found, compare its return type with an explicit type,
or use it as the inferred type for `auto`.

Insert the new variable only after all checks succeed. For `auto`,
also append its name and inferred type to an output list. Print that
list only after the entire program succeeds; if a later line fails,
print only its error.

Before each line, the variable map contains exactly the types established
by earlier valid declarations. Therefore argument lookup uses precisely
the allowed variables. Signature lookup implements the exact overload
rule, and the explicit return-type comparison implements initialization.
Checking these steps in the required order gives the highest-priority
error on the earliest erroneous line.

Let L be the total input length. With hash maps, parsing, signature
construction and lookup take `O(L)` expected time, with `O(L)` memory.

In the first own example, count is inferred as int and label as string; the explicit value and saved are omitted. In the second, item is declared twice on line 2, so Double declaration wins even though the argument and function are also unknown. In the third, Combine expects (string, int), not (int, string); the error on line 3 suppresses both earlier inferred types.

Pitfalls:

- preserve argument order and distinguish function-name case;
- a missing function does not take priority over an unknown argument;
- check redeclaration before examining the right-hand side;
- the new variable cannot refer to itself before it is declared;
- `auto` becomes a concrete type and never appears in a call signature;
- do not convert `int` to `real` implicitly;
- zero-argument functions and empty successful output are both valid.

Independent verification parses an anchored punctuation-aware grammar into an AST, scans function and variable lists linearly, and selects the highest-priority error after establishing the possible violations. It uses no packed signatures or signature hash keys. Probes cover all final-declaration alternatives over known, unknown, self and duplicate variables, argument order/count, case-sensitive names, empty output, maximum identifiers, colliding table slots and a late error after earlier auto declarations.

## Optimized solutions

Only optimized C++, Go and Rust encode argument types in two bits. Codes 1/2/3 are nonzero, so concatenation preserves both order and arity; up to ten arguments occupy at most 20 bits. Empty arguments have code zero. Return type is kept separately and never participates in overload selection. C++ reads string_view identifiers from each line, keeps the name as a string and uses a nested map for its packed argument code.

Go packs each case-sensitive name into two uint64 words, Rust into one u128. A letter uses a nonzero six-bit digit (1..52); twenty letters occupy at most 120 bits, so both encodings are exact and distinguish length, case and prefixes. Each has separate fixed tables for functions and variables. Exact encoded keys are compared while probing: a hash collision does not equate names. Go has 256 slots per table, Rust 128; each stores at most 100 entries, so an empty slot always exists. Two-bit argument codes fit uint32/u32. The type-zero sentinel means empty, not a stored auto type: successful auto declarations acquire a concrete type before insertion.

Python instead streams byte lines, translates punctuation to spaces, and stores byte-string tuple keys (function name followed by argument types). It does not use the two-bit argument encoding or packed identifiers. The simple Python version uses regular-expression tokens from the entire input and string tuple keys. All versions preserve the semantic error order and delay inferred output until complete success.

C++ #11317599 is 0.015 s / 444 KB versus simple #11321281 at 0.015 s / 512 KB: tied displayed time, less memory. Go #11322931 is 0.031 s / 332 KB versus #11322077 at 0.015 s / 1300 KB; Rust #11323109 is 0.046 s / 212 KB versus #11322078 at 0.031 s / 480 KB. These compact Go/Rust runs use less memory but have higher displayed times, so do not call them measured time improvements. Python #11322360 is 0.078 s / 576 KB versus #11321164 at 0.093 s / 652 KB; one observed clock step does not prove a stable causal speedup. Meaningful simple sources remain, including the single Java implementation #11321204. Every pair is from its own Accepted run.

## Language notes

Let L be total input bytes, f/n header/declaration counts, M the longest line and U buffered inferred-output bytes. Standard hash-map versions take expected O(L) time with bounded names/ten arguments; the worst-case hash cost is not claimed constant. A common conservative space bound is O(L). More specifically, basic Python and Rust retain the complete input, while C++/Go/Java and optimized Python process lines with maps and inferred output, O(f+n+M+U) under the identifier/argument bounds.

Fixed Go/Rust tables are deterministic linear probing, not randomized expected-cost guarantees. With T slots (256/128), a worst-case bound is O(L+(f+n)T), absorbing at most ten argument lookups per declaration. Their space is O(T+M+U) plus fixed I/O buffers; the whole input is not retained. Go uses 4096-byte syscall reads and retries EINTR; its 512-byte initial line buffer can grow with append. Rust uses locked BufRead/read_until and an initial 512-byte Vec. With the prescribed spacing a declaration is at most 370 characters before newline, within that initial capacity. Both inferred-output buffers hold 100·(20+3+6+1)=3000 bytes. Go advances partial writes and retries EINTR; Rust writes the used Cursor prefix only on success. A later error emits only its error, with Go resetting its buffered prefix and Rust leaving it unwritten. Tests fill all 3000 bytes and force 100 colliding 20-letter keys in each table, then separately fail on declaration 100 after 99 inferred lines. Identifiers cross 4096/8192-byte input boundaries without inventing spacing outside the valid grammar.

The [shared criteria](../../RATING_CRITERIA.md) compare time only below 1024 KB, both metrics otherwise; exact-compiler groups of 1–10 override ordinary rank with the selected rival plus the prescribed time allowance. C++ has 16 eligible current rivals after excluding four sub-0.015 s records: both times rank 1/17 and pass. Java has nine exact rivals; third #6682630 at 0.124 s / 1948 KB permits 0.14260 s / 2240.20 KB, so 0.109 s / 1224 KB passes both. Python has four exact CPython rivals among seven current-family entries: third #10889211 at 0.093 s / 800 KB permits 0.109 s, so both 0.093 and 0.078 pass time only. Rust has no current rival and explicitly falls back to one Rust 1.45 entry; both time places 2/2 pass ordinary top ten, with memory below 1024 KB excluded.

The complete Go family cache contains no eligible rivals: the compact source's numerical target is unknown, not a measured failure. Preserve its existing asterisk and explain that uncertainty. The unchanged simple Go and Accepted C++ reference support an individual qualitative review in the private ledger; this covers the language without assigning either Go source a numerical rank or using a 30% improvement waiver. Previous model-assisted batch provenance is retained separately. These are saved snapshots, not live positions; no source or Accepted metric/ID pair changed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1891_parsing.cpp](1891_parsing.cpp) | G++ 13.2 x64 | parsing | O(L) expected time; O(L) space | AC | 0.015 s | 512 KB | 11321281 |
| [1891_parsing.go](1891_parsing.go) | Go 1.14 x64 | parsing | O(L) expected time; O(L) space | AC | 0.015 s | 1300 KB | 11322077 |
| [1891_parsing.java](1891_parsing.java) | Java 1.8 | parsing | O(L) expected time; O(L) space | AC | 0.109 s | 1224 KB | 11321204 |
| [1891_parsing.py](1891_parsing.py) | Python 3.12 x64 | parsing | O(L) expected time; O(L) space | AC | 0.093 s | 652 KB | 11321164 |
| [1891_parsing.rs](1891_parsing.rs) | Rust 1.75 x64 | parsing | O(L) expected time; O(L) space | AC | 0.031 s | 480 KB | 11322078 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1891_parsing_optimized.cpp](1891_parsing_optimized.cpp) | G++ 13.2 x64 | parsing | O(L) expected time; O(L) space | AC | 0.015 s | 444 KB | 11317599 |
| [1891_parsing_optimized.go](1891_parsing_optimized.go) \* | Go 1.14 x64 | parsing | O(L + (f + n) T) worst time; O(T + M + U) space | AC | 0.031 s | 332 KB | 11322931 |
| [1891_parsing_optimized.rs](1891_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(L + (f + n) T) worst time; O(T + M + U) space | AC | 0.046 s | 212 KB | 11323109 |
| [1891_parsing_optimized.py](1891_parsing_optimized.py) | Python 3.12 x64 | parsing | O(L) expected time; O(L) space | AC | 0.078 s | 576 KB | 11322360 |

\* Go: Accepted, but no eligible rivals establish a numerical rating. The existing marker records that unknown state, not a measured failure; qualitative coverage uses the separately reviewed unchanged basic source.

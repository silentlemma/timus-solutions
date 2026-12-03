# 2002. Tracking Account Registration and Sessions

[Timus 2002](https://acm.timus.ru/problem.aspx?space=1&num=2002) · difficulty 72 · implementation

Original problem by Kirill Borozdin; Ural Regional Team Programming Contest 2013.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `2002_implementation_optimized.py` — #11335706, 0.062 s / 808 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

## Task

Simulate a registry of user accounts, initially empty. A request
registers a name and password, logs in with a password, or logs out by
name. Every request must emit exactly the specified response, testing
errors in their prescribed order. Registration creates an offline
account. Failed requests leave all existing passwords and sessions
unchanged.

## Input

The first line contains the integer n (1≤n≤100). Each of the next n lines contains one request: `register name password`, `login name password`, or `logout name`. Names and passwords are case-sensitive, nonempty strings of at most 30 ASCII characters with codes 33–126. They contain no whitespace, but may contain punctuation or equal command words. Time limit: 0.5 seconds; memory limit: 64 MB.

## Output

One response line per request. Preserve the exact English spelling,
colon, spaces and punctuation below. For each command, test its table
rows from top to bottom.

| Condition | Response | Change |
| --- | --- | --- |
| register: name exists | `fail: user already exists` | none |
| register: otherwise | `success: new user added` | store password, offline |
| login: name missing | `fail: no such user` | none |
| login: wrong password | `fail: incorrect password` | none |
| login: already online | `fail: already logged in` | none |
| login: otherwise | `success: user logged in` | online |
| logout: name missing | `fail: no such user` | none |
| logout: already offline | `fail: already logged out` | none |
| logout: otherwise | `success: user logged out` | offline |

## Checking

The repository reads expected and actual output in text mode, normalizing CRLF and CR line endings to LF. It then removes all trailing whitespace from each complete output and compares the remaining characters exactly. Trailing spaces and extra blank lines at the end are ignored; other spaces and the normalized line breaks must match.

## Examples

```
14
register Orbit p!7
login Orbit p!7
login Orbit wrong
register Orbit new
login Orbit p!7
logout Orbit
login orbit p!7
logout Orbit
login Orbit new
login Orbit p!7
logout missing
register logout login
login logout login
logout logout
```

```
success: new user added
success: user logged in
fail: incorrect password
fail: user already exists
fail: already logged in
success: user logged out
fail: no such user
fail: already logged out
fail: incorrect password
success: user logged in
fail: no such user
success: new user added
success: user logged in
success: user logged out
```

This own example registers Orbit with password p!7 and logs in. A wrong password is reported even while online; duplicate registration with new changes neither the password nor the active session. After logout, lowercase orbit is a different missing name and a repeated logout fails. The rejected replacement password still fails, while p!7 works. Finally an account literally named logout is registered with password login, logged in and logged out. The fourteen requests cover all eight reply strings and wrong-password errors in both online and offline states.

## Solution

Keep a hash map from each name to its password and online flag. For every request, look up its name and test the response table from top to bottom; the first matching condition gives the reply and the only state change. Let L≤30 be the maximum name or password length. Under constant-average hash lookup, processing n requests takes expected O(nL), not an unconditional worst-case bound. A conservative collision-heavy bound across these implementations is O(n²L); it need not be tight for every runtime. Reading and writing add O(I+O) for input/output byte counts I and O.

The five simple files retain the command history and replies as well as up to n accounts: O(nL) logical data, including O(n) fixed-size replies. Ordinary Rust additionally retains its full input String; Java and Python read a complete current request line while building their histories. Under bounded ordinary line formatting I=O(nL), so the space bound is O(nL). Arbitrarily padded input can add input/line storage up to O(I).

Pitfalls:

- for login, a wrong password is reported before "already logged in";
- registration does not log the user in;
- failed requests change nothing, and a lookup never creates an account;
- names and passwords are compared exactly, case included.

## Optimized solutions

`2002_implementation_optimized.py` keeps the same dictionary, exact byte credentials and error precedence. It tokenizes the input once, consumes each failed command’s full arity, collects replies, joins them and writes once. Expected time is O(I+O), storage O(I+O+A) for account data A; this deliberately retains input/output rather than streaming like Java/Rust. The account dictionary and reply list belong to respond and are released when that function returns the joined bytes. The later os._exit(0) inside main skips cleanup of its retained input tokens and interpreter teardown, not cleanup of respond’s already-finished locals. Fixed messages are the specification’s replies, not a table of task answers. Teaching versions remain.

**Historical measurements before the comment-only resubmission.** Exact-source Python 3.12 x64 Accepted #11327495: 0.078 s / 848 KB. The saved compiler-cohort comparison of 20 November 2026 gives time rank 5/69 and memory rank 66/69. Memory below 1024 KB is waived, so only time is required: rank 5 passes the shared rule and the row correctly has no asterisk. Earlier #11324845 on PyPy 3.10 x64 (0.109 s / 252 KB) is a separate historical pair, not this source’s current measurement. Teaching sources remain unchanged.

**Historical measurements before the comment-only resubmission.** - `2002_implementation_optimized.py`: 0.078 s / 848 KB; retained teaching base `2002_implementation.py`: 0.093 s / 576 KB.

`2002_implementation_optimized.rs`. Keep the same account HashMap and login-state machine, including error precedence. Read and process each command immediately; store byte names/passwords only for registered accounts and emit the fixed reply directly. Do not retain the command history or reply strings. Expected O(I+O) time for input/output bytes and O(A+T) storage for account data A and the largest current command T, with standard randomized hashing.

Compared with `2002_implementation.rs`: time 0.046 s → 0.015 s; memory 460 KB → 280 KB.

`2002_implementation_optimized.java`. Keep the same account map and error precedence, including checking the password before the already-online condition. Process one request and emit its reply immediately instead of retaining all commands, replies and the joined answer. Java stores one Account per registered name and uses fixed I/O buffers. Space is O(U) account records plus the current bounded-length request, where U<=n. With names/passwords at most 30 characters, expected hash-table processing is O(n), not a worst-case hashing guarantee. Failed commands leave state unchanged. Registration remains offline.

Compared with `2002_implementation.java`: time 0.140 s → 0.109 s; memory 664 KB → 640 KB.

The optimized C++ solution reads the words with `scanf` into buffers of
31 bytes instead of `iostream` and answers every request at once instead
of storing all requests and replies first: 212 KB instead of 516 KB,
with the same time.

The optimized Go solution parses the requests by hand from a 1 KB
buffered reader instead of `fmt.Fscan` and answers each one at once
through a buffered writer, with no list of commands: 0.015 s instead of
0.046 s and 936 KB instead of 1124 KB.

## Language notes

All five simple implementations keep commands and replies; C++ uses string vectors, Go slices of strings, Java String[] lists, Python parsed request lists and Rust owned strings plus the whole input String. Optimized C++ uses 31-byte scanf token arrays and replies with puts; Go uses 1 KB input/output buffers and a 30-byte token array; Java uses fixed 1 KB I/O buffers and per-account objects; Rust reads native bytes through getchar, keeps registered account byte vectors and writes replies through putchar. These four process requests without retaining their history. Python’s batch representation and actual exit lifetime are described above. ASCII 33–126 credentials of length at most 30 fit the fixed token arrays and remain case-sensitive.

Earlier notes cited the 18 November 2026 snapshot. The saved Java source #11325028 (0.109 s / 640 KB) has time rank 26/249 and memory rank 29/249. Only time is required below 1024 KB, and rank 26 is within the top 15% (ceiling 38). Its memory rank is descriptive, as is Python’s 66/69 memory rank above.

All five families use the shared [rating criteria](../../RATING_CRITERIA.md), including time-only comparison below 1024 KB and the prescribed reference/tick allowance for 1–10 exact-compiler rivals. Rivals faster than 0.015 s are excluded before cohort selection; only our own faster times are normalized to 0.015 s. There is no separate first-place target or 30% improvement rule. Distinct simple versions require correctness and remain even when only an optimized source covers the fast set.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2002_implementation.cpp](2002_implementation.cpp) | G++ 13.2 x64 | implementation | O(n L) expected | AC | 0.015 s | 516 KB | 11292443 |
| [2002_implementation.go](2002_implementation.go) | Go 1.14 x64 | implementation | O(n L) expected | AC | 0.046 s | 1124 KB | 11292444 |
| [2002_implementation.java](2002_implementation.java) | Java 1.8 | implementation | O(n L) expected | AC | 0.140 s | 664 KB | 11303527 |
| [2002_implementation.py](2002_implementation.py) | Python 3.12 x64 | implementation | O(n L) expected | AC | 0.093 s | 576 KB | 11292445 |
| [2002_implementation.rs](2002_implementation.rs) | Rust 1.75 x64 | implementation | O(n L) expected | AC | 0.046 s | 460 KB | 11292448 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2002_implementation_optimized.cpp](2002_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n L) expected | AC | 0.015 s | 212 KB | 11303656 |
| [2002_implementation_optimized.go](2002_implementation_optimized.go) | Go 1.14 x64 | implementation | O(n L) expected | AC | 0.015 s | 936 KB | 11303790 |
| [2002_implementation_optimized.java](2002_implementation_optimized.java) | Java 1.8 | implementation | O(n) expected | AC | 0.109 s | 640 KB | 11325028 |
| [2002_implementation_optimized.py](2002_implementation_optimized.py) | Python 3.12 x64 | implementation | O(I + O) expected time; O(I + O + A) storage | AC | 0.062 s | 808 KB | 11335706 |
| [2002_implementation_optimized.rs](2002_implementation_optimized.rs) | Rust 1.75 x64 | implementation | Expected O(I+O) time; O(A+T) space | AC | 0.015 s | 280 KB | 11325537 |

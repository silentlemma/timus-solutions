# 1871. Seismic Waves

[Timus 1871](https://acm.timus.ru/problem.aspx?space=1&num=1871) · difficulty 623 · dijkstra

Original problem by Dmitry Ivankov, from the Open Ural FU Championship, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Every Twitter user has a list of followers, who see all of the user's
tweets. A follower may retweet a tweet: the string "RT @nick: " is put
in front of it, where nick is the user whose tweet or retweet is
repeated. A message longer than 140 characters is never sent. The first
user tweets about an earthquake; who learns about it?

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

The first line contains integer n (2≤n≤100). Each of the next n lines gives a user name, a nonnegative integer k (0≤k≤n−1), and k distinct names of other selected users who follow this user. All n user names are distinct and case-sensitive, with 1–30 uppercase or lowercase Latin letters. The last line is the original tweet by the first described user: a nonempty string of at most 140 characters, with ASCII codes 32 through 127 inclusive. Leading and trailing spaces belong to the tweet and count towards its length.

## Output

The number of users who learn about the earthquake, then their names in
any order, one per line.

## Checking

The manifest uses checker.py. It reads the expected and candidate answers as whitespace-separated tokens, requires the declared count to equal the number of supplied names, rejects duplicate names, and compares the case-sensitive name sets without considering order. The count token must also equal the expected count token literally, so an extra leading zero is rejected. This checker trusts the expected informed-user set; it does not derive message propagation from the input. Independent length-state exploration verifies the stored answers and generated reference outputs separately.

## Examples

### Example 1

Input:

```
6
Ada 2 Bo Cy
Bo 1 Dee
Cy 1 Bo
Dee 0
Eve 1 Fox
Fox 1 Eve
Stay outside.
```

Output:

```
4
Ada
Bo
Cy
Dee
```

## Solution

A user publishing a message of length at most H=140 shows it to every follower. A follower can publish its retweet only if adding the sender's prefix adds 6+|name(sender)| characters without exceeding H. These are different conditions: a follower can learn the news even when its own retweet would be too long.

Let d[u] be the shortest message user u can publish. The source starts at the original tweet length; every directed edge u→v has positive weight 6+|name(u)|. A shorter message always leaves at least as much room for every later prefix. Thus array-based Dijkstra, selecting the smallest unfinished d in O(n) per sender, finds all sendable users. Values above 140 need not be processed. The answer is those senders together with all their followers, including the ones unable to retweet. Cycles cannot improve a length because every edge costs at least seven characters.

In our example the original tweet has 13 characters. Ada's retweets at Bo and Cy have length 22. Bo can forward to Dee with length 30; Dee has no followers. Eve and Fox form a disconnected cycle, so the answer contains exactly Ada, Bo, Cy and Dee.

Let E be the total number of follower entries, I the input bytes, and B the longest input line. The five basic versions retain adjacency lists and scan up to n distances per sender. C++ performs ordered-map name lookups while relaxing edges and forming the answer: O(I+n²+(n+E) log n) time. Go/Java/Rust use hash maps, giving expected O(I+n²+E); Python resolves names to integer adjacency lists before its Dijkstra loop and has the same expected bound. Name lengths are bounded by 30. Hash-based bounds assume ordinary lookup behavior, not a collision-proof guarantee. Since E≤n(n−1), the familiar summaries are O(n² log n) for C++ and expected O(n²) for the others when input parsing is suppressed.

Basic C++/Java retain O(n+E) bounded-length names/adjacency entries plus the current line, for O(n+E+B) peak storage. Basic Go retains string slices backed by the description lines; Python retains its whole split input plus both name and integer lists; Rust retains the input String and borrowed lists. A safe bound for these three is O(I+n+E). Output contains at most 100 names of at most 30 letters. No n-by-n distance matrix is allocated. Spaces in the tweet, length exactly 140, repeated paths, and a longer-hop route with shorter names must all be handled.

## Optimized solutions

All three compact versions process increasing integer lengths from the original length through H=140. A bucket holds users that could send at that length; a sent mask suppresses later stale entries. Positive prefix costs ensure the first processed occurrence is shortest. Processing a sender first marks every follower informed, then schedules followers' retweets only when their longer length is within H. Rust and Python terminate when every user is informed; Go finishes the bucket loop. Early termination is valid because the required output is the informed set.

Go reads the complete input, records follower-list positions, then parses them again into fixed two-word masks. It stores a mask per user and per length bucket. With W=ceil(n/64) generalized mask words, its expected time is O(I+(n+H)W), including parsing all E entries in I. The actual source allocates for M=100 users, W_M=2: peak O(I+(M+H)W_M+M), including both raw bytes and the input string. It never stores an E-element integer edge list.

Rust streams through a 1024-byte input buffer, interns names into a 256-slot open-addressed table, and stores each audience and bucket in u128. At most 100 names fit below the table's capacity; collisions are resolved by comparing the full name and linear probing, not by trusting the hash. Names may be interned before their own description, but the first described user receives id 0 and every later row resolves to the same id. Tweet length parsing skips only the last account line, then counts every tweet byte except its line ending. Under the fixed n≤100 and name length≤30 bounds, masks and bounded probing take constant work; expected total time is O(I+n+H). If the name domain were generalized, adversarial collisions could add a factor n to interning, so the hash bound is not a worst-case linear guarantee. All arrays, buffers and output capacity are fixed: O(1) auxiliary storage for this problem, independent of I and E. OUTPUT_SIZE=100·31+3+1=3104 covers all names, separators and the count.

Python reads every description line and retains each raw follower tail. Only when that user can send does it split the tail and map names to bit masks; it does not skip reading the other input lines. The set removes repeated powers before sum builds their union (the input itself promises distinct followers). Masks contain at most 100 bits, at most four 30-bit CPython limbs, so their operations have bounded cost here. Expected time is O(I+E+n+H), with O(I+n+H) storage; the stored tails still count. If n were unbounded, big-integer limb costs would have to be included. The function returns as soon as all users know the news.

Recorded same-run pairs remain unchanged: Go 0.031 s/1524 KB → 0.031 s/1024 KB; Rust 0.031 s/552 KB → 0.031 s/204 KB; Python 0.093 s/1096 KB → 0.078 s/628 KB. Go and Rust tie in time in these runs; the changes mainly reduce memory. All simple versions and substantive comments are preserved.

## Language notes

All ports count ASCII tweet bytes as characters and preserve its leading/trailing spaces. The array-Dijkstra sources are retained for clarity; bucketed masks exploit the fixed 140-character limit. The Rust streaming parser and fixed u128 storage differ from Go's retained whole input and Python's retained raw follower tails. The generator now sorts its set of names before seeded shuffling; fixed seed/mode therefore reproduces byte-identical input across Python hash seeds.

Apply the shared [rating criteria](../../RATING_CRITERIA.md), including time alone below 1024 KB (strictly below), exact-compiler sparse references, one displayed tick of time allowance, and explicit old-compiler fallback. Cached C++ has 29 current rivals: time rank 1/30 at 672 KB passes time alone. Java has 12 current rivals: time 3/13 and memory 6/13 at 1600 KB both pass top ten. Go has no current rival but one Go 1.3 result. Under the ordinary all-version fallback, the base is time 1/2, memory 2/2; compact is 1/2 for both. Both pass top ten; compact uses exactly 1024 KB, so memory is compared. The old claim that there are no Go rivals is incorrect.

CPython has three exact rivals: the third, submission 10762869, uses 0.109 s/944 KB. Its limits are 0.12535 s and 1085.60 KB when memory applies. Base 0.093 s/1096 KB misses memory and stays as a teaching version; compact 0.078 s/628 KB passes time alone. Rust has no eligible foreign result in any compiler version, so no numerical rank is known. Its historical compact asterisk remains; an individual source-bound comparison against the unchanged Accepted C++ reference gives qualitative coverage without inventing a rank. No Accepted measurement or submission id changes with these documentation/test fixes.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321936 · Go 1.14 x64 №11322073 · Java 1.8 №11321776 · Python 3.12 x64 №11321779 · Rust 1.75 x64 №11322074.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1871_dijkstra.cpp](1871_dijkstra.cpp) | G++ 13.2 x64 | dijkstra | O(I + n^2 + (n + E) log n) | AC | 0.015 s | 672 KB | 11321936 |
| [1871_dijkstra.go](1871_dijkstra.go) | Go 1.14 x64 | dijkstra | O(I + n^2 + E), expected | AC | 0.031 s | 1524 KB | 11322073 |
| [1871_dijkstra.java](1871_dijkstra.java) | Java 1.8 | dijkstra | O(I + n^2 + E), expected | AC | 0.109 s | 1600 KB | 11321776 |
| [1871_dijkstra.py](1871_dijkstra.py) | Python 3.12 x64 | dijkstra | O(I + n^2 + E), expected | AC | 0.093 s | 1096 KB | 11321779 |
| [1871_dijkstra.rs](1871_dijkstra.rs) | Rust 1.75 x64 | dijkstra | O(I + n^2 + E), expected | AC | 0.031 s | 552 KB | 11322074 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1871_dijkstra_optimized.go](1871_dijkstra_optimized.go) | Go 1.14 x64 | dijkstra | O(I + (n + H)W), expected | AC | 0.031 s | 1024 KB | 11317173 |
| [1871_dijkstra_optimized.rs](1871_dijkstra_optimized.rs) \* | Rust 1.75 x64 | dijkstra | O(I + n + H), expected | AC | 0.031 s | 204 KB | 11323125 |
| [1871_dijkstra_optimized.py](1871_dijkstra_optimized.py) | Python 3.12 x64 | dijkstra | O(I + E + n + H), expected | AC | 0.078 s | 628 KB | 11322813 |

\* Rust has no eligible foreign result in any compiler version, so its numerical rating is unknown. The historical marker is retained; separate source-bound manual review provides qualitative coverage.

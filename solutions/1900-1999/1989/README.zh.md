# 1989. 字母替换后的回文查询

[Timus 1989](https://acm.timus.ru/problem.aspx?space=1&num=1989) · 难度 338 · strings, fenwick, hashing

原题作者 Mikhail Rubinchik，出自 2013 年乌拉尔联邦大学公开团体锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

维护由 `n` 个小写英文字母组成的字符串。每次操作修改一个位置，或询问一个闭区间子串从左到右与从右到左是否相同。共有 `m` 次操作，`5≤n,m≤100000`，位置从 1 开始。时间限制 0.5 秒，内存限制 64 MB。

## 输入

第一行给出字符串，第二行给出 m，随后 m 行每行一个操作。 `change i a` 将位置 `i` 改为小写拉丁字母 `a`，`1≤i≤n`。`palindrome? l r` 查询闭区间 `l..r`，`1≤l≤r≤n`。允许将某个字母改成原来的值。

## 输出

按查询顺序输出：回文为 `Yes`，否则为 `No`。修改操作不输出内容。

## 评测方式

按记号逐个比较输出。

## 样例

输入：

```
abccax
14
palindrome? 1 6
palindrome? 2 5
change 6 a
change 5 b
palindrome? 1 6
palindrome? 2 5
change 3 z
palindrome? 2 5
change 4 z
palindrome? 1 6
palindrome? 3 4
palindrome? 6 6
change 6 a
palindrome? 1 6
```

输出：

```
No
No
Yes
Yes
No
Yes
Yes
Yes
Yes
```

自建样例中，abccax 和内部的 bcca 都不是回文。把第 6、5 位改为 a、b 后得到 abccba，整个字符串和 bccb 都是回文。把第 3 位改为 z 会破坏内部回文，再把第 4 位改为 z 则恢复为 abzzba。中间的 zz 和最后单个字母都是回文。再次把第 6 位赋为 a 不改变字符串，所以最终整串查询仍为 Yes。

## 解法

### 精确的镜像缓冲区：C++、Go、Python、Rust

保存字符串 `s` 和反串 `t`，维持 `t[n−1−i]=s[i]`。修改时同时写入对应的两个位置。把查询转换为从零开始的半开区间 `[l,r)`，则它的反串就是 `t[n−r:n−l]`，直接与 `s[l:r]` 比较。

初始构造满足不变量，每次双写也保持不变量，即使字母没有改变。对区间内任意偏移 `j`，有 `t[n−r+j]=s[r−1−j]`。所以两个区间相等，当且仅当原子串的每一对镜像字符相等。这证明答案是精确的，没有哈希碰撞。单字符及左右端点都符合相同公式。

设所有查询长度之和为 `L`。初始化 `O(n)`，单次修改 `O(1)`，单次查询至多与子串长度成正比，总时间 `O(n+m+L)`，最坏 `O(nm)`，并非对数时间。C++ 使用 `memcmp`，Go 使用 `bytes.Equal`，Rust 使用切片相等，CPython 使用 `bytearray.startswith` 比较反串的 `memoryview`。这些连续比较在本机实现中执行。Python 视图能看到点修改，查询不复制字符数据，也不改变缓冲区长度。

程序实际上只需比较 `h=floor((r−l)/2)` 个字符，即 `s[l:l+h]` 与 `t[n−r:n−r+h]`。每对镜像字符恰好比较一次，奇数长度的中间字符与自身相等。单字符时两段均为空，结果为真。

### Java 的树状数组过滤与精确验证

取 B = 131，p = 1000000007。两个树状数组分别存储位置 i 的 ASCII 码乘以 Bⁱ 和 Bⁿ⁻¹⁻ⁱ 后模 p 的值。将每个节点的值累加到父节点即可在线性时间内建树。一次替换会改变同一位置的两个权值。对半开区间 [l,r)，将正向区间和乘以 Bⁿ⁻ʳ，反向区间和乘以 Bˡ。回文的镜像字符对应相同的指数，因此余数必相等。余数不同即可排除回文。余数相同时 Java 直接检查镜像字符对，余数碰巧相等也不会导致误判。

Java 和优化版 Python 维护字母频次并缓存一个已验证的回文区间。一次修改最多影响其中一对镜像字符，因此能精确更新不匹配对数并回答重复查询。若该数为零，同中心的任意内层区间也为回文。全串只有一种字符时无需扫描。设 V 为加权和相等后进入精确验证的所有区间的 ⌊(r−l)/2⌋ 之和。即使很早就发现不匹配，也按整个半长计费，从而涵盖 Python 两次切片复制和比较的开销。两版耗时 O(n + m log n + V)，最坏为 O(n + mn)。Java 连同答案占用 O(n+m) 空间。

## 优化解法

C++ 和 Rust 用线段树维护 64 字符块的正反多项式值。值不同即可排除回文，相等时仍须精确镜像比较或使用未变数据上已证实的结果。经过足够多次无修改的扫描后，可用 Manacher 半径查询。字母改变后，静态半径和旧版本的证明失效。Rust 仅对同一中心和同一版本复用结论。回文去掉最外层的若干对字符后仍是回文，而不匹配的字符对在扩大区间后仍然存在。C++ 用位标记不同的相邻字符，另用两层位图分别标记下层的非零字，从而在查找下一处分界时跳过空组。C++ 还维护所跟踪区间的不匹配计数，并用当前字符重新检查保存的不匹配位置。最坏时间仍为 O(n + mn)。

PyPy 版使用相同的树状数组过滤，并同步维护反向字节数组，以便精确比较两个半区间的切片。它直接解析 I 字节的输入并分批输出答案。计入临时切片共占 O(n+I) 空间。

与表中的基础版本相比，本次记录有以下差异。相差一个计时刻度不能证明稳定加速。

- **C++** — 耗时更短，内存更少。
- **Python 3.12 x64 → PyPy 3.10 x64** — 耗时更短，内存更多。
- **Rust** — 耗时更短，内存更少。

## 各语言说明

字母采用 ASCII 编码。查询时，Java 先把前缀差化为模 p 的非负余数，再乘以对齐所需的幂。更新时，先用 long 将有符号的字母编码差乘以相应的幂，再将余数化为非负数。两种乘积的绝对值均小于 p² < 1.01·10¹⁸。树状数组的每个节点都小于 p，因此两项相加不会超出 int。前缀和最多用 long 累加 17 个节点。无需模逆元。Java 使用字节缓冲输入。Go 代码兼容 1.14。

直接比较的版本保存 O(n) 的字符串数据及至多 O(m) 个答案。Go 和 Rust 基础版还保留 I 字节输入，总空间为 O(n+m+I)。Rust 优化版按 4096 字节分块读取命令，占 O(n+m) 空间。直接比较的 Python 版使用 CPython 3.12。反复比较长区间可能耗费平方时间。静态 Manacher 半径在修改后失效，每次修改都重建也可能耗费平方时间。

测试生成的陷阱：第 26–29 个生成器用例（`generated_exhaustive5` 至 `generated_exhaustive8`）只使用 `5..8` 的长度。二元模式 `exhaustiveN` 生成 `m=N·2^N·(1+N(N+1)/2)` 次操作。因此 `exhaustive4` 违反 `n≥5`，而 `exhaustive9` 生成 211968 次操作，超过 `m≤100000`。生成器会在构造操作序列前拒绝 `5..8` 以外的长度。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1989_strings.cpp](1989_strings.cpp) | G++ 13.2 x64 | strings | O(n+m+L) | AC | 0.375 s | 1560 KB | 11292373 |
| [1989_strings.go](1989_strings.go) | Go 1.14 x64 | strings | O(n+m+L) | AC | 0.265 s | 10216 KB | 11292374 |
| [1989_strings.java](1989_strings.java) | Java 1.8 | strings | O(n + m log n + V) | AC | 0.125 s | 6324 KB | 11344297 |
| [1989_strings.py](1989_strings.py) | Python 3.12 x64 | strings | O(n+m+L) | AC | 0.500 s | 9896 KB | 11292375 |
| [1989_strings.rs](1989_strings.rs) | Rust 1.75 x64 | strings | O(n+m+L) | AC | 0.281 s | 5200 KB | 11292377 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1989_hashing_strings_optimized.cpp](1989_hashing_strings_optimized.cpp) | G++ 13.2 x64 | hashing, strings | O(N+MN) conservative worst case; O(N) storage | AC | 0.031 s | 512 KB | 11344252 |
| [1989_fenwick_optimized.py](1989_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(n + m log n + V) | AC | 0.250 s | 10368 KB | 11344300 |
| [1989_hashing_strings_optimized.rs](1989_hashing_strings_optimized.rs) | Rust 1.75 x64 | hashing, strings | O(nm) worst-case time; O(n+m) space | AC | 0.062 s | 1312 KB | 11344254 |

# 1209. 连写的 1、10、100、1000 中的数字

[Timus 1209](https://acm.timus.ru/problem.aspx?space=1&num=1209) · 难度 34 · math

原题作者 Alexey Lakhtin，出自 2002 年 10 月 USU Open Collegiate Programming Contest（Junior Session）。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

把 10 的各次幂依次写下：`110100100010000…`。对最多 65535 个位置
`1 ≤ K < 2³¹`，输出每个位置上的数字。

时间限制：1 秒。内存限制：64 MB。

## 输入

首行是整数 `1 ≤ N ≤ 65535`。接下来 `N` 行各给一个整数位置 `1 ≤ K ≤ 2³¹ − 1`。

## 输出

用空格分隔的 `N` 个数字。

## 检查

`tests/tests.json` 使用 `tokens`：按顺序比较 N 个数字，忽略空白和换行；多出或缺少 token 均失败。自制样例包含两种数字和相邻块起点。其余测试覆盖最大查询数、大判别式、重复查询、所有小位置及长零段。

## 样例

### 样例 1

输入：

```
8
1
2
3
4
10
11
15
16
```

输出：

```
1 1 0 1 0 1 0 1
```

## 解法

写下的第 `m` 个幂是 `10^(m−1)`，占 `m` 位，所以它从位置
`1 + (1 + 2 + … + (m − 1)) = 1 + m(m − 1)/2` 开始，它唯一的 1 就在那里。位置 `K`
上是 1 当且仅当对某个 `m` 有 `K − 1 = m(m − 1)/2`，也就是
`8(K − 1) + 1 = (2m − 1)²` 是完全平方数。每个位置 `O(1)`。

在给定整数范围内，全部查询的算术时间为 `O(N)`。令 `I` 为输入字节数。基础 C++、Java 保留 `O(N)` 个答案字符；基础 Go 使用有界库缓冲流式处理。基础 Python、Rust 保留全部输入，空间为 `O(I + N)`。优化 C++、Rust 使用有界输入输出缓冲；优化 Python 使用 4096 字节输入/输出块及未完 token，在合法位置范围内同样有界。这些存储与每次查询 `O(1)` 算术工作分开计算。

注意事项：

- `8(K − 1) + 1` 可达约 `1.7·10¹⁰`，超出 32 位；
- 本题判别式小于 `2^34`，可由 binary64 精确表示；在此范围内正确舍入的平方根不会越过整数边界。
  保留的整数修正是防御性步骤，最终用精确的平方比较决定是否入选。

答案已在 1 到 65535 的所有位置、随机位置以及 1 附近的位置上与另一份独立解答比对。

## 优化解法

**Python。** 保留精确 isqrt 判定：8*(K-1)+1 为完全平方数时位置 K 入选。 输入改用 4096 字节块并保留未完 token。 一次 extend 加入数字和分隔符，输出 bytearray 达到 4096 字节即写出，不积累全部问题和答案。 整块恰好写满时也补最终换行。 整数有界，算术工作 O(N)，输入输出缓冲有界；没有浮点舍入或答案表。 直接写出及 os._exit(0) 均在 main 内。

优化 C++ 源码保留浮点平方根校正及精确整数比较。 它通过 16 KB `fread` 缓冲解析输入，以 4 KB `fwrite` 缓冲输出数字和分隔符，替代逐字符 `getchar`/`putchar`。 词元可跨越读取边界，不保留完整答案字符串。 算术与顺序不变：有界长度位置的处理为 O(N)，固定缓冲空间 O(B)。 Rust 保留 1 KB 输入缓冲和 `BufWriter`。

## 各语言说明

- Python 用精确的 `math.isqrt`；其他语言用整数比较修正浮点平方根。

Go 和 Java 的基础实现已满足性能要求，同时承担两种角色。C++、Python、Rust 则在易读基础版旁保留独立优化实现。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1209_math.cpp](1209_math.cpp) | G++ 13.2 x64 | math | O(N) time; O(N) output | AC | 0.062 s | 388 KB | 11283621 |
| [1209_math.go](1209_math.go) | Go 1.14 x64 | math | O(N) time; bounded I/O buffers | AC | 0.062 s | 2664 KB | 11283625 |
| [1209_math.java](1209_math.java) | Java 1.8 | math | O(N) time; O(N) output | AC | 0.062 s | 1372 KB | 11283627 |
| [1209_math.py](1209_math.py) | Python 3.12 x64 | math | O(N) time; O(I + N) space | AC | 0.125 s | 6556 KB | 11283626 |
| [1209_math.rs](1209_math.rs) | Rust 1.75 x64 | math | O(N) time; O(I + N) space | AC | 0.015 s | 3160 KB | 11283628 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1209_math_optimized.cpp](1209_math_optimized.cpp) | G++ 13.2 x64 | math | O(N) time; bounded I/O buffers | AC | 0.015 s | 96 KB | 11335144 |
| [1209_math_optimized.py](1209_math_optimized.py) | Python 3.12 x64 | math | O(N) time; bounded I/O buffers | AC | 0.078 s | 780 KB | 11335137 |
| [1209_math_optimized.rs](1209_math_optimized.rs) | Rust 1.75 x64 | math | O(N) time; bounded I/O buffers | AC | 0.015 s | 188 KB | 11303961 |

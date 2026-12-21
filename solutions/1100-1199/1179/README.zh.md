# 1179. 文本中数最多的进制

[Timus 1179](https://acm.timus.ru/problem.aspx?space=1&num=1179) · 难度 295 · strings

原题作者 Pavel Atnashev，出自 2002 年 2 月 16 日在叶卡捷琳堡举行的第三届乌拉尔国立大学个人程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一段至多 1 MB 的文本由数字、大写拉丁字母、空格和换行组成；字母是从 `A = 10`
到 `Z = 35` 的数字。在 `K` 进制中，数是由该进制数字组成的极大连续段。求 2 到
36 之间使文本中数的个数最多的进制 `K`（并列时取最小的），以及这个个数。

时间限制：1 秒。内存限制：64 MB。

## 输入

文本。

## 输出

`K` 和数的个数。

## 评测方式

本地检查器按空白字符切分输出，要求恰好有两个记号，并按顺序逐一精确比较文本。多余的前导零会导致不匹配。

## 样例

### 样例 1

输入：

```
B1CB1CB1
ZBZ B
```

输出：

```
12 5
```

## 解法

逐个枚举 `k=2..36`。扫描文本，记住前一字符是否为该进制的数字。数字前面是
分隔符时恰好开始一个数，因此每个极大连续段只计一次，也包含从文本首字符开始的段。
只在严格增大时更新最佳进制，平局自然取较小值。时间 `O(35L)`，保存文本需 `O(L)`。

Python 用原生字节操作实现同一扫描：前置分隔符，将字符翻译为零（分隔符）或一
（数字），然后数 `01`。此双字节模式不会自重叠。进制增大时扩充数字表。
空文本或没有数字输出 `2 0`；空格、换行分隔数字，`Z` 在 36 进制才是数字。

## 优化解法

把分隔符和最左侧假想字符的值设为 36。相邻值 (a,b) 恰在进制区间 [max(2,b+1),a] 内开始一个数。区间非空时，在左端加一，在右端后一位减一。前缀和给出各进制的段数。按进制递增扫描，保留首个最大值。C++、Go 和 Rust 先统计相邻对，耗时 O(L+37²)。Java 和 Python 直接更新区间端点，在块间传递前一个值，耗时 O(L+36)。

与表中的基础版本相比，本次记录有以下差异。相差一个计时刻度不能证明稳定加速。

- **C++** — 耗时更短，内存更少。
- **Go** — 耗时更短，内存更多。
- **Python** — 耗时更短，内存更少。
- **Java** — 耗时更短，内存更少。
- **Rust** — 耗时更短，内存更少。

## 各语言说明

C++、Java 和 Python 的优化版可用固定空间流式扫描。Go 和 Rust 保存 O(L) 字节输入。另一个 Python 基础版本分别统计每个递减字节对，总耗时 O(37²L)，空间 O(L)。两个字节不同，故同一对不会自重叠。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1179_bruteforce_strings.cpp](1179_bruteforce_strings.cpp) | G++ 13.2 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.171 s | 2836 KB | 11309345 |
| [1179_bruteforce_strings.go](1179_bruteforce_strings.go) | Go 1.14 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.203 s | 3136 KB | 11309346 |
| [1179_bruteforce_strings.java](1179_bruteforce_strings.java) | Java 1.8 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.406 s | 3464 KB | 11309350 |
| [1179_bruteforce_strings.py](1179_bruteforce_strings.py) | Python 3.12 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.218 s | 3128 KB | 11309344 |
| [1179_bruteforce_strings.rs](1179_bruteforce_strings.rs) | Rust 1.75 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.031 s | 2128 KB | 11309349 |
| [1179_strings.py](1179_strings.py) | Python 3.12 x64 | strings | O(37^2 L) time; O(L) space | AC | 0.640 s | 3100 KB | 11283287 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1179_strings_optimized.cpp](1179_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(L+37^2) time | AC | 0.031 s | 116 KB | 11283281 |
| [1179_strings_optimized.go](1179_strings_optimized.go) | Go 1.14 x64 | strings | O(L+37^2) time | AC | 0.015 s | 3160 KB | 11283283 |
| [1179_strings_optimized.py](1179_strings_optimized.py) | Python 3.12 x64 | strings | O(L+36) time; bounded block/table space | AC | 0.203 s | 496 KB | 11343998 |
| [1179_strings_optimized.java](1179_strings_optimized.java) | Java 1.8 | strings | O(L+36) time; bounded block/table space | AC | 0.140 s | 404 KB | 11343997 |
| [1179_strings_optimized.rs](1179_strings_optimized.rs) | Rust 1.75 x64 | strings | O(L+37^2) time | AC | 0.015 s | 2124 KB | 11283294 |

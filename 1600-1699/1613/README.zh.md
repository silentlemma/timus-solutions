# 1613. 献给统计爱好者

[Timus 1613](https://acm.timus.ru/problem.aspx?space=1&num=1613) · 难度 141 · binary_search

原题作者 Alexander Ipatov，出自 2008 年 3 月 29 日第十二届乌拉尔竞技编程锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

n 个城市（1 ≤ n ≤ 69 999）各自运送了一定数量的乘客，都在 1 到 10⁹ − 1 之间。
对 q 个查询（1 ≤ q ≤ 69 999）`l r x` 中的每一个，回答编号在 l 到 r 之间的城市
中是否有恰好运送 x 人的。输出 q 个字符组成的字符串，`1` 表示是，`0` 表示否。

时间限制：1 秒。内存限制：64 MB。

## 输入

n、n 个数、q，然后是 q 行 `l r x`，其中 1 ≤ l ≤ r ≤ n，1 ≤ x < 10⁹。

## 输出

答案字符串。

## 检查

本地测试使用`judging: tokens`：按空白分隔的输出词元必须与参考词元逐字符串相等。答案为一个恰有q个二进制字符的词元，按查询顺序排列。首尾空白忽略，但把字符分成多个词元、增加词元、改变字符或长度均拒绝。不进行数值正规化或浮点容差比较。

## 样例

### 样例 1

输入:

```
6
8 3 8 5 3 9
7
1 6 8
2 2 8
2 5 3
4 6 8
3 3 8
1 6 10
6 6 9
```

输出:

```
1010101
```

## 解法

把 (数量, 城市编号) 对排序。数量为 x 的城市于是连成一块，按编号排列。
对每个查询，二分查找第一个不小于 (x, l) 的对：若它的数量等于 x 且城市
编号不超过 r，答案为是。`O((n + q) log(n + 1))`。

易错点：

- 答案是一个没有分隔符的字符串；
- 城市必须在 l 或之后找到，而不只是在某处数量为 x（测试 04）。

## 优化解法

优化的 C++ 解法从 4 KB 缓冲区中手工解析数字，而不是用 `scanf`，并把每一对打包成
一个 `uint64_t`：乘客数小于 10⁹ < 2³⁰，放在城市编号所占的 17 位之上，因为
`n ≤ 69 999 < 2¹⁷`。这些键存放在固定数组中，按普通整数排序；一次查询就是对
`(x << 17) + l` 做一次 `lower_bound`，再与 `(x << 17) + r` 比较；每个答案用
`putchar` 直接输出，而不是先放进 `std::string`：
[1613_binary_search_optimized.cpp](1613_binary_search_optimized.cpp)。

优化的 Go 解法从 `bufio.Reader` 中逐字节解析数字，而不是用带 1 MB 缓冲区的
`bufio.Scanner` 加 `strconv.Atoi`，并用一个存放打包对的 `uint64` 切片代替乘客
数、城市和顺序的四个 `int` 切片：乘客数小于 10⁹ < 2³⁰，放在城市编号所占的 17 位
之上，因为 `n ≤ 69 999 < 2¹⁷`。一次查询就是对 `(x << 17) + l` 做一次
`sort.Search`，再与 `(x << 17) + r` 比较；答案直接写入 `bufio.Writer`：
[1613_binary_search_optimized.go](1613_binary_search_optimized.go)。

优化的 Java 解法从 64 KB 缓冲区中手工解析数字，而不是用 `StreamTokenizer`，并把
每一对打包成一个 `long`，乘客数放在城市编号所占的 17 位之上
（`n ≤ 69 999 < 2¹⁷`）。对普通 `long` 数组排序既不需要每个城市一个 `int[]` 对
象，也不需要比较器；一次查询就是对 `(x << 17) | l` 做一次
`Arrays.binarySearch`：[1613_binary_search_optimized.java](1613_binary_search_optimized.java)。

优化的 Python 解法按 8 KB 分块读入，逐块转换其中的词，而不是一次切分整个输入。它
把每一对打包成一个整数，乘客数放在城市编号所占的 17 位之上
（`n ≤ 69 999 < 2¹⁷`），这样排好序的列表里是普通整数而不是元组；答案收集在
`bytearray` 中，而不是字符串列表：[1613_binary_search_optimized.py](1613_binary_search_optimized.py)。

优化的 Rust 解法从 4 KB 缓冲区中手工解析数字，而不是把整个输入（可达约 2 MB）读
进 `String`；排序的数对和二分查找不变：[1613_binary_search_optimized.rs](1613_binary_search_optimized.rs)。

### 实测改进

每个优化版本均已获 Accepted，且相对同语言的基础版本，时间或内存至少降低 30%。基础源代码均保留。负的降低比例表示开销增加。星号只表示尚未达到排名目标。

- `1613_binary_search_optimized.cpp`: 时间降低 +81.87%; 内存降低 +18.18%; 基础版本: `1613_binary_search.cpp`.

- `1613_binary_search_optimized.go`: 时间降低 +25.81%; 内存降低 +74.47%; 基础版本: `1613_binary_search.go`.

- `1613_binary_search_optimized.java`: 时间降低 +30.13%; 内存降低 +45.22%; 基础版本: `1613_binary_search.java`.

- `1613_binary_search_optimized.py`: 时间降低 +31.78%; 内存降低 +83.68%; 基础版本: `1613_binary_search.py`.

- `1613_binary_search_optimized.rs`: 时间降低 +0.00%; 内存降低 +79.96%; 基础版本: `1613_binary_search.rs`.

## 语言说明

设I为原始输入长度。排序耗时O(n log(n+1))，每查询O(log(n+1))，含输入输出总计O(I+(n+q)log(n+1))。数值位宽受限时I=O(n+q)；表用O((n+q)log(n+1))，涵盖n=1时仍需线性处理q查询和输出。即使乘客数相同，城市ID不同使所有排序键唯一，因此Java binarySearch找到唯一精确键或lower_bound插入点。17位城市字段可区分全部69999编号；30位计数字段使键小于2^47，可在Java long中保持正数并适合uint64。

教学C++/Java存O(n)对及O(q)输出；Java另有每城市一个int[]与对象排序工作空间。教学Go分配四个n长度int切片、q输出字节和固定1MiB Scanner缓冲。教学Python保留全部输入词元、n元组及q答案字符串，空间O(I+n+q)；教学Rust保留输入String、n对及q输出字节，同阶。排序工作区/栈包括在这些界内。教学版本及有意义注释保留。

压缩Go存n个uint64键并以固定缓冲输出：O(n)数值空间，另固定I/O缓冲与O(log(n+1))排序栈。C++无论实际n大小都固定预留69999键即559992字节，加4096输入字节与排序栈；流式输出，无q长度答案数组。优化Java存n个long、q个char及输出String副本与64KiB输入缓冲，O(n+q)空间。优化Python存n个打包整数、q答案字节、8192字节输入块及有界未完成整数/块词元，排序临时区和输出副本仍O(n+q)；即使输入只有一长行也不保留全文。优化Rust仍用n个(u32,u32)对、q输出字节和4096字节输入块，O(n+q)，不保存全文String。

当前缓存中每个优化行均符合，教学Go、Java、Rust也符合；C++和Python由优化方案覆盖。统一采用[排名标准](../../RATING_CRITERIA.md)，内存严格小于1024KB时仅比较时间。上述降低比例为历史成对Accepted观测，不是改善30%的独立准入规则。源文件与编译器、Accepted、时间、内存配对不变。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1613_binary_search.cpp](1613_binary_search.cpp) | G++ 13.2 x64 | binary_search | O((n + q) log(n + 1)) | AC | 0.171 s | 748 KB | 11288259 |
| [1613_binary_search.go](1613_binary_search.go) | Go 1.14 x64 | binary_search | O((n + q) log(n + 1)) | AC | 0.062 s | 5876 KB | 11288261 |
| [1613_binary_search.java](1613_binary_search.java) | Java 1.8 | binary_search | O((n + q) log(n + 1)) | AC | 0.156 s | 3388 KB | 11304478 |
| [1613_binary_search.py](1613_binary_search.py) | Python 3.12 x64 | binary_search | O((n + q) log(n + 1)) | AC | 0.343 s | 26612 KB | 11288262 |
| [1613_binary_search.rs](1613_binary_search.rs) | Rust 1.75 x64 | binary_search | O((n + q) log(n + 1)) | AC | 0.062 s | 3692 KB | 11288265 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1613_binary_search_optimized.cpp](1613_binary_search_optimized.cpp) | G++ 13.2 x64 | binary_search | O((n + q) log(n + 1)) | AC | 0.031 s | 612 KB | 11304474 |
| [1613_binary_search_optimized.go](1613_binary_search_optimized.go) | Go 1.14 x64 | binary_search | O((n + q) log(n + 1)) | AC | 0.046 s | 1500 KB | 11304475 |
| [1613_binary_search_optimized.java](1613_binary_search_optimized.java) | Java 1.8 | binary_search | O((n + q) log(n + 1)) | AC | 0.109 s | 1856 KB | 11304479 |
| [1613_binary_search_optimized.py](1613_binary_search_optimized.py) | Python 3.12 x64 | binary_search | O((n + q) log(n + 1)) | AC | 0.234 s | 4344 KB | 11304476 |
| [1613_binary_search_optimized.rs](1613_binary_search_optimized.rs) | Rust 1.75 x64 | binary_search | O((n + q) log(n + 1)) | AC | 0.062 s | 740 KB | 11304477 |

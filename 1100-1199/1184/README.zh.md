# 1184. 把电缆切成 K 段等长电缆时的最大长度

[Timus 1184](https://acm.timus.ru/problem.aspx?space=1&num=1184) · 难度 244 · binary_search

原题作者 Vladimir Pinaev 和 Roman Elizarov，出自 2001–2002 年 ACM ICPC 东北欧区域赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定 N 根电缆，切出至少 K 段相同长度的电缆，长度必须为整数厘米，求最大长度。
每段来自同一根电缆，余料不可拼接。`1≤N,K≤10000`；每根长 1 m 至 100 km，
含边界，精确到厘米。时间限制 1 秒，内存 64 MB。

## 输入

首行 N、K；接下来 N 行各一个以米为单位的长度，小数点后恰有两位。

## 输出

输出以米为单位的最大可行长度，小数部分恰有两位。若连正整数厘米长度都不能
得到 K 段，输出 `0.00`。

## 评测方式

比较唯一的输出词元，包括小数点后两位。

## 样例

### 样例 1

输入：

```
3 7
4.17
3.08
2.54
```

输出：

```
1.27
```

## 解法

把每根读成整数厘米 c。既然恰有两位小数，删掉小数点即可精确转换；不要用
二进制浮点数乘 100。范围 `100≤c≤10⁷`。

试取正长度 L，一根可切 `floor(c/L)` 段。`F(L)=Σ floor(c/L)` 不递增，
故 `F(L)≥K` 是单调判定。基础版在零到最长电缆之间二分最大的可行整数 L。
零只是无正答案的哨兵，从不作除数。采用上中位数，即使下界为零，只要需要迭代，
试探值仍为正。

L 可行则更小的正长度都可行；L 不可行则更大都不可行。保留可行下侧、丢弃不可能
部分，最终剩下最大值。输出 `L/100` 与两位余数，必要时补零。时间 `O(N log C)`，
空间 `O(N)`，`C=max(c)≤10⁷`；保留的输入词也应计入。即使每根至少一米，
答案仍可能为零。

## 优化解法

下述更紧边界及达到 K 后提前停止仅用于优化 C++、Java、
Python、Rust。Go 的输入输出版仍用 low=0、high=M，每次
遍历全部电缆，存 int64 长度；不计算 S，也不在 K 处停止。
其改进为词元读取及固定整数输出。两种搜索都正确，最坏
时间 O(N log C)、电缆空间 O(N)。Go 用 8192 字节可重填
输入缓冲，仅保留当前词元，不保留全部输入。

这四份优化实现保留同一精确整数二分，使用更紧的已证明边界和紧凑输入存储。
设 M 为最长长度、S 为总长。最长的一根就能切 K 段长 `floor(M/K)` 的电缆，
故正的 `low=M/K` 可行，零仍作哨兵。任意可行 L 都有 `L≤M`、`K·L≤S`，
所以 `high=min(M,floor(S/K))`，不会丢掉最优解。

low<high 时取 `mid=(low+high+1)/2`，即使 low=0 仍为正。段数累加达到 K
即停止，其余项非负，判定不变。常减少实际工作，最坏仍为 `O(N log C)`。
单根长度与搜索边界适合 32 位；S 可达 `10¹¹`，原生语言必须用 64 位累加，段数
也用宽类型。尤其先在 64 位中取 `min(M,S/K)`，再转 32 位；回归例
`S/K=2³²+100` 会抓到提前截断的错误。

C++、Java 用有限字节缓冲直接读入 32 位数组，跳过长度词的小数点。Java 避免
完整输入字符串、long 数组及区域化格式器。Rust 用有限读取缓冲和 Vec<u32>，
不保留完整输入字符串或逐词替换。CPython 按规定逐行读入 `array('I')`，不保留
全部输入词或装箱 int 列表。I/O 缓冲固定，长度存储线性，五份清晰基础源码逐字节保留。

## 各语言说明

两个 Go 版本都增量读入。优化版以 8192 字节可重填缓冲区、专用词元转换和整数格式化替代 fmt 的扫描和输出。表中 Go、Python 和 Rust 在用时相同时节省内存，C++ 和 Java 两项均有改善。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1184_binary_search.cpp](1184_binary_search.cpp) | G++ 13.2 x64 | binary_search | O(N log C) | AC | 0.031 s | 280 KB | 11283357 |
| [1184_binary_search.go](1184_binary_search.go) | Go 1.14 x64 | binary_search | O(N log C) | AC | 0.031 s | 1688 KB | 11283358 |
| [1184_binary_search.java](1184_binary_search.java) | Java 1.8 | binary_search | O(N log C) | AC | 0.125 s | 6284 KB | 11283361 |
| [1184_binary_search.py](1184_binary_search.py) | Python 3.12 x64 | binary_search | O(N log C) | AC | 0.078 s | 1580 KB | 11283360 |
| [1184_binary_search.rs](1184_binary_search.rs) | Rust 1.75 x64 | binary_search | O(N log C) | AC | 0.015 s | 420 KB | 11283363 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1184_binary_search_optimized.cpp](1184_binary_search_optimized.cpp) | G++ 13.2 x64 | binary_search | O(N log C) | AC | 0.015 s | 168 KB | 11308739 |
| [1184_binary_search_optimized.java](1184_binary_search_optimized.java) | Java 1.8 | binary_search | O(N log C) | AC | 0.093 s | 448 KB | 11308743 |
| [1184_binary_search_optimized.py](1184_binary_search_optimized.py) | Python 3.12 x64 | binary_search | O(N log C) | AC | 0.078 s | 516 KB | 11308745 |
| [1184_binary_search_optimized.rs](1184_binary_search_optimized.rs) | Rust 1.75 x64 | binary_search | O(N log C) | AC | 0.015 s | 220 KB | 11308751 |
| [1184_binary_search_parsing_implementation_optimized.go](1184_binary_search_parsing_implementation_optimized.go) | Go 1.14 x64 | binary_search, parsing, implementation | O(N log C) | AC | 0.031 s | 1332 KB | 11331018 |

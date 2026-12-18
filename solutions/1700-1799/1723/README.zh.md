# 1723. 出现次数最多的子串

[Timus 1723](https://acm.timus.ru/problem.aspx?space=1&num=1723) · 难度 62 · strings

原题作者 Ivan Burmistrov（由 Olga Soboleva 准备），出自 2009 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

时间限制：0.5 秒。内存限制：64 MB。

给定单词的每个子串都是一个咒语，其威力是它在单词中出现的次数（重叠的也计入）。输出一个威力最大的咒语。

## 输入

一个非空单词，由不超过 50 个小写拉丁字母组成。

## 输出

任意一个威力最大的咒语。

## 检查

清单用自定义检查器。输出恰好一个非空 token，且为输入子串。检查器逐起点统计含重叠的出现次数，要求与参考答案次数相等。任何并列最强子串均可，包括多字母串；忽略外围空白，拒绝额外 token，无数值容差。检查器信任参考强度。固定测试用保存的答案，生成测试用已证明正确的基础 C++ 参考。穷举子串可独立验证最优性，但不是此运行器执行的额外检查。

## 样例

### 样例 1

输入：

```
pqrpqrpqr
```

输出：

```
pqr
```

## 解法

非空子串的每次出现都始于首字母的一次不同出现，故频次不超过该字母；最高频字母达到全部子串的最大值。计 26 字母并任选最大。重叠不破坏映射：`abababa` 有三个 `aba`，却有四个 `a`。自编例中 `pqr` 出现三次，与 `p`、`q`、`r` 并列，也合法最强。

n≤50 为词长，A=26 固定字母表，I 为物理输入。教学计数时间 O(n+A)，表中 O(n) 视 A 常数及紧凑输入 I=O(n)。C++/Go 存词和 A 计数，空间 O(n+A)。Java Scanner 存词并在 toCharArray() 创建临时 n 字符数组，峰值算法空间 O(n+A)，另库/运行时缓冲。Python Counter 从临时输入串建立并存至多 A 项，most_common(1) 只选一个最大而非全排序；含输入 O(n+A)，计数器本身 O(A)。Rust 保留全部输入 String 及 A 计数，O(I+A)。单字母加换行输出为常数空间。这些载荷界不是评测 RSS 预测。

## 优化解法

C++ 用 getchar() 边读边计，不存词：O(I+A) 时间、O(A) 辅助空间，另固定标准 I/O 缓冲。Java 同样用 System.in.read() 在线维护最大并输出两字节；26 个有符号 byte 计数安全，每项≤50<128。O(I+A) 时间、O(A) 空间，无 Scanner、存词或 toCharArray()。Python 保留 strip 后输入字节，对 26 字母各做 word.count：O(I+An) 时间，含 read/strip 的峰值 O(I+n+A)，紧凑输入和固定 A 时 O(n)。用 C 字节扫描代替 Counter 分配，不是流式常数空间。max 选字母序首个最大，其他版本可选不同并列答案。

## 语言说明

C++/Go 普通词输入，Java 基础用 Scanner 和临时字符数组；Python 基础 Counter，快版字节计数；Rust 存 stdin 并去首尾换行。流式 C++/Java 忽略非字母分隔。在合法小写 ASCII 单词及 CRLF/EOF 下等价，索引安全。并列答案可为长子串，虽然各程序输出一字母。现有 Go/Rust 教学文件已合格，无需相同快版副本。

所有语言家族采用统一[排名标准](../../RATING_CRITERIA.md)，包括严格低于 1024 KB 时只比时间，以及同编译器小样本的参考/刻度规则。优化 Java 提供合格覆盖，保留其易读教学版。已有 Go、Rust 教学文件已合格，无需重复优化副本。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1723_strings.cpp](1723_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 352 KB | 11303504 |
| [1723_strings.go](1723_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1068 KB | 11289348 |
| [1723_strings.java](1723_strings.java) | Java 1.8 | strings | O(n) | AC | 0.125 s | 1556 KB | 11303505 |
| [1723_strings.py](1723_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 404 KB | 11289349 |
| [1723_strings.rs](1723_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 228 KB | 11289353 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1723_strings_optimized.cpp](1723_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 84 KB | 11303635 |
| [1723_strings_optimized.java](1723_strings_optimized.java) | Java 1.8 | strings | O(N) time; 26 byte counters | AC | 0.109 s | 308 KB | 11327830 |
| [1723_strings_optimized.py](1723_strings_optimized.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 372 KB | 11335678 |

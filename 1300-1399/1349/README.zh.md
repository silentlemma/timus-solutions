# 1349. 农场

[Timus 1349](https://acm.timus.ru/problem.aspx?space=1&num=1349) · 难度 51 · math

原题署名作者为 Pierre Fermat，出自 2005 年 3 月中学生锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定 n（0 ≤ n ≤ 100），求三个 1 到 100 之间、互不相同的整数 a、b、c，使 aⁿ + bⁿ = cⁿ；取 a 最小的，其次 b
最小，再次 c 最小；若不存在则输出 −1。

时间限制：1 秒。内存限制：64 MB。

## 输入

整数 n。

## 输出

a、b 和 c，或 −1。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
0
```

输出：

```
-1
```

### 样例 2

输入：

```
1
```

输出：

```
1 2 3
```

## 解法

- n = 0：任何数的 0 次幂都是 1，而 1 + 1 永远不等于 1，所以无解。
- n = 1：a + b = c，三个数互不相同时最小的选择是 1 2 3。
- n = 2：最小的勾股数 3 4 5 在要求的顺序中排第一。
- n ≥ 3：根据费马大定理，aⁿ + bⁿ = cⁿ 没有正整数解。

`O(1)`。

注意事项：

- n = 0 时虽然所有幂都相等，但仍然无解（测试 01）；
- 三个数必须不同，这排除了 n = 1 时 1 1 2 这样的答案。

对 n 从 0 到 5 枚举所有不超过 100 的三元组，得到相同的答案。

## 优化解法

`1349_math_optimized.py`. 保留完整数学分类：仅幂一、二有正整数解，最小三元组为 1,2,3 与 3,4,5；幂零及大于二无解。去除唯一十进制 token 的外空白、可选加号与前导零，直接比较字节 1、2，无需 int 或答案字典。完整写出固定答案后 os._exit(0)。I 输入字节需 O(I) 解析，数学工作恒定，无任意预制答案表。新 CPython 0.062 s/644 KB 对旧 PyPy 0.109 s/172 KB，明确内存增加，保留教学版。

Python #11327873 `0.062 s / 644 KB` 按统一的仅时间标准以 5/130 通过；
低于 1024 KB，不要求内存名次 98/130。没有单独第一名目标或 Python 星号。
此前 PyPy #11325067 `0.109 s / 172 KB` 是另一历史测量对，并非当前 CPython
源码的指标。教学实现保留。

- `1349_math_optimized.py`: 0.062 s / 644 KB; 保留教学基础版 `1349_math.py`: 0.093 s / 336 KB.

优化解法输出同样的三种答案。Java 用 `System.in.read` 手工解析指数，而不是
`Scanner`：0.062 s，而不是 0.125 s；316 KB，而不是 1612 KB。Rust 用 `write_all`
输出字节串形式的答案，而不是 `println!`：0.031 s，而不是 0.062 s；212 KB，而不是
232 KB。

## 各语言说明

数学分类和 Python 的两项答案字典均为 O(1) 时间/空间。包含 I 字节输入
后，解析时间为 O(I)，并非仅常数次算术。两个 Rust 文件保存 String，
优化 Python 保存输入字节及 strip 副本，空间 O(I)。简单 Python 暂存一行，
空间 O(行长)。C++/Go/Java 不显式保存整个输入，数学状态 O(1)，另有解析器
缓冲及词元存储。任意长拼写的保守全程序空间上界为 O(I+1)；普通有界
输入和固定输出下这些成本均为常数。

适用统一的[标准](../../RATING_CRITERIA.md)：排除快于 0.015 s 的对手，
无单独第一名或改善 30% 准入。优化 Java 时间 1/267 通过。Go 两个精确
版本对手取第二参考，上限 0.031 s / 1154.60 KB，1064 KB 时两项均须
比较。Rust 三个精确对手取第三参考，时间上限 0.062 s，两版本均仅按
时间通过。历史成对测量与有意义的基础源码保留。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1349_math.cpp](1349_math.cpp) | G++ 13.2 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.015 s | 124 KB | 11285147 |
| [1349_math.go](1349_math.go) | Go 1.14 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.015 s | 1064 KB | 11285150 |
| [1349_math.java](1349_math.java) | Java 1.8 | math | O(I) input; O(1) mathematical cases | AC | 0.125 s | 1612 KB | 11285153 |
| [1349_math.py](1349_math.py) | Python 3.12 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.093 s | 336 KB | 11285152 |
| [1349_math.rs](1349_math.rs) | Rust 1.75 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.062 s | 232 KB | 11285154 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1349_math_optimized.java](1349_math_optimized.java) | Java 1.8 | math | O(I) input; O(1) mathematical cases | AC | 0.062 s | 316 KB | 11303601 |
| [1349_math_optimized.rs](1349_math_optimized.rs) | Rust 1.75 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.031 s | 212 KB | 11303602 |
| [1349_math_optimized.py](1349_math_optimized.py) | Python 3.12 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.062 s | 644 KB | 11327873 |

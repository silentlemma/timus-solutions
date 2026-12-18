# 1138. 加薪百分比为整数的最长工资序列

[Timus 1138](https://acm.timus.ru/problem.aspx?space=1&num=1138) · 难度 204 · dp

原题出自 2001 年 10 月 17–18 日在雷宾斯克举行的俄罗斯中部赛区四分之一决赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一位程序员的第一份工资恰好是 `s`，之后每份工资都是正整数，并比前一份
高出前一份工资的整数百分比（即对相邻工资 a<b，100(b−a)/a 是正整数），最后一份不超过 `n`，`1 ≤ n, s ≤ 10000`。求最多可能有
多少份工作（包括第一份）。

时间限制：1 秒。内存限制：64 MB。

## 输入

一行给出两个用空格分隔的整数 n 和 s。

## 输出

输出最大工作数。若 s > n，输出零。

## 评测方式

检查器比较一个整数词元，忽略两端的空白。

## 样例

### 样例 1

输入：

```
18 3
```

输出：

```
5
```

## 解法

令 `jobs[a]` 为从 `s` 开始、以工资 `a` 结束的最多工作数。转到 `b>a` 合法当且仅当
`100(b−a)` 能被 `a` 整除。四种原生语言的教学版逐个尝试更大的整数工资，更新
`jobs[b]=max(jobs[b],jobs[a]+1)`，初始只有 `jobs[s]=1`。工资严格递增，升序就是
拓扑序；归纳可知每条最长路径都被考虑。时间 `O(n²)`，空间 `O(n)`。

已接受的教学 Python 直接枚举正整数百分比：对每个可达 `a`，尝试
`p≤floor(100(n−a)/a)`，仅当 `a*p % 100 == 0` 时转到 `a+a*p/100`。
每个合法后继恰好对应一个百分比，因此 DP 证明不变，不需要 gcd 推导。
至多 `O(P n log n)` 次检查，`P=100`，空间 `O(n)`；这不是平方级工资对枚举。
该版本由 PyPy 3.10 接受。早期 Python 工资对版本超时，不发布。

`s>n` 输出零，否则计入第一份工作。加薪必须为正，跳过不可达工资。乘积不超过
一百万，工作数不超过 10000，原生 32 位整数足够。

## 优化解法

令 P=100，g=gcd(a,P)。条件 a | P(b−a) 等价于 a | Pb。约去 g 后，因为 a/g 与 P/g 互质，条件变为 (a/g) | (b−a)。依次枚举不超过 n 的 b=a+a/g, a+2a/g, …。它们恰好是从 a 出发的合法后继，因此原动态规划仍然成立。

工资 a 至多有 Pn/a 次转移。对调和级数求和并计入欧几里得算法，在 P 固定时耗时 O(P n log n + n log P)。由于 gcd(a,P)=gcd(a mod P,P)，Java 按余数预先计算并复用 P 个最大公约数。空间为 O(n+P)。

## 各语言说明

五个优化版的实测时间都更短。C++、Go、Java 和 Python 的实测内存也更低，Rust 略高。Python 还从 PyPy 换成了 CPython，因此无法单独衡量算法带来的影响。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1138_bruteforce_dp.cpp](1138_bruteforce_dp.cpp) | G++ 13.2 x64 | bruteforce, dp | O(n^2) time; O(n) space | AC | 0.125 s | 212 KB | 11341584 |
| [1138_bruteforce_dp.go](1138_bruteforce_dp.go) | Go 1.14 x64 | bruteforce, dp | O(n^2) time; O(n) space | AC | 0.546 s | 1140 KB | 11308263 |
| [1138_bruteforce_dp.java](1138_bruteforce_dp.java) | Java 1.8 | bruteforce, dp | O(n^2) time; O(n) space | AC | 0.296 s | 460 KB | 11308265 |
| [1138_bruteforce_dp.py](1138_bruteforce_dp.py) | PyPy 3.10 x64 | bruteforce, dp | O(P n log n) time; O(n) space, P=100 | AC | 0.140 s | 1988 KB | 11309354 |
| [1138_bruteforce_dp.rs](1138_bruteforce_dp.rs) | Rust 1.75 x64 | bruteforce, dp | O(n^2) time; O(n) space | AC | 0.234 s | 236 KB | 11308269 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1138_dp_optimized.cpp](1138_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.015 s | 208 KB | 11341599 |
| [1138_dp_optimized.go](1138_dp_optimized.go) | Go 1.14 x64 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.031 s | 1120 KB | 11341601 |
| [1138_dp_optimized.java](1138_dp_optimized.java) | Java 1.8 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.093 s | 448 KB | 11308275 |
| [1138_dp_optimized.py](1138_dp_optimized.py) | Python 3.12 x64 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.093 s | 468 KB | 11341602 |
| [1138_dp_optimized.rs](1138_dp_optimized.rs) | Rust 1.75 x64 | dp | O(P n log n + n log P) time; O(n+P) space, P=100 | AC | 0.046 s | 252 KB | 11341604 |
